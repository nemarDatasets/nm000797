"""Epoch-only releases (lane 9 E): files that hold separate trial segments, not one continuous recording.

Each epoch (segment) becomes its own BIDS run; segments are never concatenated and no continuity between them is
invented. The planner calls epoch_keys(path, ecfg) once per release file to list its epochs, then read_epoch(path,
ecfg, part) once per epoch (part = {'epoch': 0-based index, 'epoch_label': label used for the run entity}).

Config block `epochs` (dataset config, every fact with its evidence in the config):
  source        mat3d | csv_blocks | xlsx_sheets
  unit, unit_source   SNIRF dataUnit of the Hb channels ('' = not stated, the default)
  mat3d         one MATLAB array epochs x time x channels per file. var ('*' = the file's single variable),
                kind_from_path {regex on the file name: HbO|HbR|HbT} (exactly one must match), fs + fs_source.
                time = sample index / fs from the first sample of each epoch (the release states no epoch time axis).
  csv_blocks    one table with all epochs stacked: a new epoch starts where the time column decreases.
                time_col, columns {column name: [kind, source, detector]}, label_col (optional: every run of equal
                labels inside an epoch becomes an event, onset = its first time stamp, duration = its sample count /
                the median sample rate). Rows with an empty time cell are skipped (trailing blank lines).
  xlsx_sheets   one workbook per file, one sheet per epoch. sheet_regex (group 1 = epoch label), cond_row and
                header_row (0-based row numbers), cond_value (only columns whose cond_row cell equals it are read),
                time_col (header text), header_regex (groups kind, source, detector), marker {time, name}: one event
                at that time of the epoch time axis when it lies inside the epoch.
"""
from __future__ import annotations

import csv
import os
import re

import numpy as np

from .model import PROCESSED, Channel, Recording, Stim

_CACHE: dict = {}


def _cached(key, fn):
    if key not in _CACHE:          # one release file parsed once for all its epochs
        _CACHE.clear()
        _CACHE[key] = fn()
    return _CACHE[key]


def _kind(k):
    k = str(k).strip()
    kl = k.lower()
    for want in ('HbO', 'HbR', 'HbT'):
        if kl == want.lower():
            return want
    raise ValueError(f'unknown Hb kind {k!r}')


# ---------------------------------------------------------------- mat3d
def _mat3d(path, ecfg):
    from .readers_extra import walk, _load
    m = _load(path, 'mat')
    a = np.asarray(walk(m, ecfg.get('var', '*')), dtype=float)
    if a.ndim != 3:
        raise ValueError(f'mat3d: expected an epochs x time x channels array, got shape {a.shape}')
    return a


def _mat3d_kind(path, ecfg):
    name = os.path.basename(path)
    hits = [k for rx, k in (ecfg.get('kind_from_path') or {}).items() if re.search(rx, name)]
    if len(hits) != 1:
        raise ValueError(f'mat3d: kind_from_path matches {len(hits)} kinds for {name}')
    return _kind(hits[0])


# ---------------------------------------------------------------- csv_blocks
def _csv_blocks(path, ecfg):
    tc = ecfg['time_col']
    lc = ecfg.get('label_col')
    cols = ecfg['columns']
    with open(path, encoding='utf-8-sig', newline='') as f:
        rd = csv.DictReader(f)
        miss = [c for c in [tc] + list(cols) + ([lc] if lc else []) if c not in (rd.fieldnames or [])]
        if miss:
            raise ValueError(f'csv_blocks: columns missing from the header: {miss}')
        blocks, prev = [], None
        for r in rd:
            ts = (r.get(tc) or '').strip()
            if not ts:
                continue
            t = float(ts)
            if prev is None or t < prev:
                blocks.append({'t': [], 'x': [], 'lab': []})
            prev = t
            b = blocks[-1]
            b['t'].append(t)
            b['x'].append([float(r[c]) for c in cols])
            b['lab'].append((r.get(lc) or '').strip() if lc else '')
    return [{'t': np.asarray(b['t']), 'x': np.asarray(b['x'], dtype=float), 'lab': b['lab']} for b in blocks]


# ---------------------------------------------------------------- xlsx_sheets
def _xlsx_sheets(path, ecfg):
    import openpyxl
    rx = re.compile(ecfg['sheet_regex'])
    hrx = re.compile(ecfg['header_regex'])
    cr, hr = int(ecfg.get('cond_row', 0)), int(ecfg.get('header_row', 1))
    want = str(ecfg.get('cond_value')) if ecfg.get('cond_value') is not None else None
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    out = {}
    try:
        for sn in wb.sheetnames:
            m = rx.fullmatch(sn)
            if not m:
                continue
            rows = list(wb[sn].iter_rows(values_only=True))
            if len(rows) <= max(cr, hr) + 1:
                raise ValueError(f'xlsx_sheets: sheet {sn} has no data rows')
            hdr = [str(x).strip() if x is not None else '' for x in rows[hr]]
            cond = [str(x).strip() if x is not None else '' for x in rows[cr]]
            if ecfg['time_col'] not in hdr:
                raise ValueError(f"xlsx_sheets: no {ecfg['time_col']!r} column in sheet {sn}")
            ti = hdr.index(ecfg['time_col'])
            sel = []
            for j, h in enumerate(hdr):
                if j == ti or (want is not None and cond[j] != want):
                    continue
                mm = hrx.fullmatch(h)
                if mm:
                    sel.append((j, _kind(mm.group(1)), int(mm.group(2)), int(mm.group(3))))
            if not sel:
                raise ValueError(f'xlsx_sheets: no signal column selected in sheet {sn}')
            body = [r for r in rows[max(cr, hr) + 1:] if r and r[ti] is not None and str(r[ti]).strip() != '']
            t = np.asarray([float(r[ti]) for r in body])
            x = np.asarray([[float(r[j]) if r[j] is not None else np.nan for j, *_ in sel] for r in body], dtype=float)
            n_other = sum(1 for j, h in enumerate(hdr) if j != ti and hrx.fullmatch(h)) - len(sel)
            out[m.group(1)] = {'t': t, 'x': x, 'chans': [s[1:] for s in sel], 'n_other': n_other}
    finally:
        wb.close()
    return out


def _sheet_names(path, ecfg):
    import openpyxl
    rx = re.compile(ecfg['sheet_regex'])
    wb = openpyxl.load_workbook(path, read_only=True)
    try:
        return [rx.fullmatch(s).group(1) for s in wb.sheetnames if rx.fullmatch(s)]
    finally:
        wb.close()


# ---------------------------------------------------------------- public
def epoch_keys(path, ecfg):
    """[(0-based index, label)] of the epochs in one release file, in file order."""
    src = ecfg['source']
    if src == 'mat3d':
        n = _cached((path, 'mat3d'), lambda: _mat3d(path, ecfg)).shape[0]
        return [(i, str(i + 1)) for i in range(n)]
    if src == 'csv_blocks':
        n = len(_cached((path, 'csv'), lambda: _csv_blocks(path, ecfg)))
        return [(i, str(i + 1)) for i in range(n)]
    if src == 'xlsx_sheets':
        labs = _sheet_names(path, ecfg)
        if len(set(labs)) != len(labs):
            raise ValueError('xlsx_sheets: sheet_regex gives the same epoch label twice')
        return list(enumerate(labs))
    raise ValueError(f'unknown epochs source {src!r}')


def _sort(chans, cols):
    order = sorted(range(len(chans)), key=lambda i: (chans[i].source, chans[i].detector, chans[i].data_type_label))
    return [chans[i] for i in order], cols[:, order]


def read_epoch(path, ecfg, part) -> Recording:
    src = ecfg['source']
    unit = ecfg.get('unit', '')
    i = int(part['epoch'])
    stims, notes = [], []
    if src == 'mat3d':
        a = _cached((path, 'mat3d'), lambda: _mat3d(path, ecfg))
        kind = _mat3d_kind(path, ecfg)
        x = a[i]
        fs = float(ecfg['fs'])
        t = np.arange(x.shape[0]) / fs
        chans = [Channel(j + 1, j + 1, 0, PROCESSED, kind, unit) for j in range(x.shape[1])]
        notes += [f"one {a.shape[1]}-sample epoch of an epochs x time x channels array per run; time = sample index / "
                  f"{ecfg['fs']} Hz from the first sample of the epoch ({ecfg.get('fs_source', 'fs source not given')}); "
                  'the epoch onset relative to the task is not stated in the release',
                  f'Hb kind from the file name ({kind} only in this file)',
                  'signal arrays without a probe layout: source/detector indices are the channel numbers']
    elif src == 'csv_blocks':
        b = _cached((path, 'csv'), lambda: _csv_blocks(path, ecfg))[i]
        t, x = b['t'], b['x']
        chans = [Channel(int(s), int(d), 0, PROCESSED, _kind(k), unit) for k, s, d in ecfg['columns'].values()]
        chans, x = _sort(chans, x)
        if ecfg.get('label_col'):
            dt = float(np.median(np.diff(t))) if len(t) > 1 else 0.0
            ev = {}
            k = 0
            while k < len(t):
                j = k
                while j + 1 < len(t) and b['lab'][j + 1] == b['lab'][k]:
                    j += 1
                if b['lab'][k]:
                    ev.setdefault(b['lab'][k], []).append([t[k], round((j - k + 1) * dt, 6), 1.0])
                k = j + 1
            stims = [Stim(n, np.asarray(v, dtype=float)) for n, v in ev.items()]
            notes.append(f"events from the {ecfg['label_col']} column: each run of equal labels is one event (onset = "
                         'its first time stamp, duration = its sample count / sampling rate)')
        notes += [f"one epoch per run: the table stacks the epochs and the {ecfg['time_col']} column restarts at each "
                  'epoch; time as stated in that column (epochs are separate segments; the gaps between them are not '
                  'in the release)']
    elif src == 'xlsx_sheets':
        sh = _cached((path, 'xlsx'), lambda: _xlsx_sheets(path, ecfg))
        e = sh[str(part.get('epoch_label'))]
        t, x = e['t'], e['x']
        chans = [Channel(s, d, 0, PROCESSED, k, unit) for k, s, d in e['chans']]
        chans, x = _sort(chans, x)
        mk = ecfg.get('marker')
        if mk and len(t) and t[0] <= float(mk['time']) <= t[-1]:
            stims.append(Stim(str(mk['name']), np.asarray([[float(mk['time']), 0.0, 1.0]]), duration_known=False))
        notes += ['one sheet (one trial) per run; time as stated in the sheet time column, relative to the task '
                  'marker (epochs are separate segments; the gaps between them are not in the release)',
                  'source/detector of each column as stated by the release (column header)']
        if e.get('n_other'):
            notes.append(f"columns of other marker conditions than {ecfg.get('cond_value')} are not converted "
                         '(the release readme names these columns as the data)')
    else:
        raise ValueError(f'unknown epochs source {src!r}')
    if not len(chans):
        raise ValueError('epoch without channels')
    rec = Recording(np.asarray(x, dtype=float), np.asarray(t, dtype=float), chans, [],
                    max(c.source for c in chans), max(c.detector for c in chans), stims=stims,
                    source_format='epochs:' + src)
    rec.notes += notes
    rec.meta['_forbidden'] = []
    return rec
