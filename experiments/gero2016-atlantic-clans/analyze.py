#!/usr/bin/env python3
"""Audit overlap and transfer of T-5076, #5649, and W01 on Gero et al. (2016) Atlantic clans.

Pure Python 3.11+ standard library only. Implements frozen plan.md.
Run with:
    python3 -O -I -B experiments/gero2016-atlantic-clans/analyze.py --self-test
    WHALES_DATA_DIR=<dir> python3 -O -I -B experiments/gero2016-atlantic-clans/analyze.py
    WHALES_DATA_DIR=<dir> python3 -O -I -B experiments/gero2016-atlantic-clans/analyze.py --no-write
"""
from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import io
import math
import os
import random
import re
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLAN_SHA256 = "be9665424cb1386832a4af0d2249c2a9a5f34648c0025f5193b47e3384f7a0ed"
MANIFEST_SHA256 = "b03a9f936854b82755501a5cf69f731c9dd0f940acfb19225c576fd6b2f52d93"

TINY = 1e-12
MIN_GAP_S = 0.015
MIN_N = 4
MAX_N = 10
BAR_R = 0.3302
BAR_R2 = 0.0493
BAR_P = 0.05
MIN_CLUSTERS_B = 8
MIN_CODAS_B = 300
MIN_CLUSTERS_C = 8
MIN_CODAS_C = 100
BOOT_B = 2000
PERM_P = 1999
SWEEPS_MAIN = 50
N_NULL_MAIN = 999
SWEEPS_SENS = 200
N_NULL_SENS = 499

SEED_B_BOOT = 20270102
SEED_B_PERM = 20270103
BAND_EDGES_LOG = {
    "left": (-0.12, 0.12),
    "middle": (0.20, 0.44),
    "right": (0.52, 0.76),
}
BAND_EDGES_LIN = {k: (math.exp(lo), math.exp(hi)) for k, (lo, hi) in BAND_EDGES_LOG.items()}
BAND_SEEDS = {"left": 20270112, "middle": 20270113, "right": 20270114}
SEED_C1_BOOT = 20270115
SEED_C2_BOOT = 20270116
SEED_C2_PERM = 20270117

UNIT_TO_CLAN_S358G = {
    "1": "EC1", "2": "EC1", "3": "EC1", "4": "EC1", "5": "EC1",
    "6": "EC1", "7": "EC1", "8": "EC1", "9": "EC1",
    "10": "EC2", "11": "EC2",
}
UNIT_TO_S01_EXPECTED = {
    "1": ("EC1", "A"), "2": ("EC1", "D"), "3": ("EC1", "F"),
    "4": ("EC1", "J"), "5": ("EC1", "N"), "6": ("EC1", "R"),
    "7": ("EC1", "T"), "8": ("EC1", "U"), "9": ("EC1", "V"),
    "10": ("EC2", "P"), "11": ("EC2", "K"),
}
BAD_TYPES = frozenset({"", "noise", "699", "na", "#n/a", "nan", "unk", "unknown", "?"})
REGULAR_LABELS = frozenset({"3r", "4r1", "4r2", "5r1", "5r2", "5r3", "7r", "9r", "10r"})

XML_NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
DMY_RE = re.compile(r"^(\d{1,2})[-/](\d{1,2})[-/](\d{4})$")


def sumprod(xs, ys):
    return math.sumprod(xs, ys) if hasattr(math, "sumprod") else math.fsum(a * b for a, b in zip(xs, ys))


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def md5_bytes(data: bytes) -> str:
    return hashlib.md5(data).hexdigest()


def verify_file_digest(path: Path, expected_sha: str, expected_bytes: int | None = None,
                       expected_md5: str | None = None, label: str = "") -> bytes:
    if not path.is_file():
        raise FileNotFoundError(f"Missing required file for {label or path.name}: {path.name}")
    raw = path.read_bytes()
    if expected_bytes is not None and len(raw) != expected_bytes:
        raise ValueError(f"Byte-size mismatch for {label or path.name}: got {len(raw)}, expected {expected_bytes}")
    got_sha = sha256_bytes(raw)
    if got_sha != expected_sha:
        raise ValueError(f"SHA-256 mismatch for {label or path.name}: got {got_sha}, expected {expected_sha}")
    if expected_md5 and expected_md5 != "NA":
        got_md5 = md5_bytes(raw)
        if got_md5 != expected_md5:
            raise ValueError(f"MD5 mismatch for {label or path.name}: got {got_md5}, expected {expected_md5}")
    return raw


def parse_finite_float(raw: str | None, *, allow_blank: bool = False) -> float | None:
    s = (raw or "").strip()
    if not s:
        if allow_blank:
            return None
        raise ValueError("Unexpected blank numeric cell")
    if s.lower() in {"nan", "+nan", "-nan", "inf", "+inf", "-inf", "infinity", "+infinity", "-infinity"}:
        raise ValueError(f"Non-finite numeric token rejected: {s!r}")
    val = float(s)
    if not math.isfinite(val):
        raise ValueError(f"Non-finite float rejected: {raw!r}")
    return val


def fmt_float(val: float | None, digits: int = 6) -> str:
    if val is None:
        return "NA"
    if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
        raise ValueError(f"Non-finite output float rejected: {val!r}")
    out = f"{val:.{digits}f}"
    if out in {"-0.000000", "-0.000000000"}:
        out = out[1:]
    if "nan" in out.lower() or "inf" in out.lower() or "e" in out.lower():
        raise ValueError(f"Invalid formatted output rejected: {out!r}")
    return out


def fmt_int(val: int | None) -> str:
    if val is None:
        return "NA"
    if isinstance(val, bool) or not isinstance(val, int):
        raise ValueError(f"Invalid integer output: {val!r}")
    return str(val)


def load_manifest_and_verify(data_dir: Path) -> dict[str, tuple[dict[str, str], bytes]]:
    # Strictly verify plan.md and manifest.csv BEFORE parsing manifest.csv
    verify_file_digest(HERE / "plan.md", PLAN_SHA256, label="plan.md")
    mbytes = verify_file_digest(HERE / "manifest.csv", MANIFEST_SHA256, label="manifest.csv")
    if b"\r" in mbytes:
        raise ValueError("manifest.csv must use Unix LF endings")
    rows = list(csv.DictReader(io.StringIO(mbytes.decode("utf-8"))))
    require(len(rows) == 4, f"Expected 4 manifest entries, got {len(rows)}")
    loaded: dict[str, tuple[dict[str, str], bytes]] = {}
    for row in rows:
        iid = row["input_id"].strip()
        fname = row["filename"].strip()
        exp_bytes = int(row["bytes"].strip())
        exp_sha = row["sha256"].strip()
        exp_md5 = row["md5"].strip()
        raw = verify_file_digest(data_dir / fname, exp_sha, exp_bytes, exp_md5, label=iid)
        loaded[iid] = (row, raw)
    return loaded


def col_to_index(ref: str) -> int:
    idx = 0
    for ch in ref:
        if "A" <= ch <= "Z":
            idx = idx * 26 + (ord(ch) - 64)
        elif "a" <= ch <= "z":
            idx = idx * 26 + (ord(ch) - 96)
        else:
            break
    require(idx >= 1, f"Bad cell reference: {ref!r}")
    return idx - 1


def read_xlsx_sheet_bytes(raw_bytes: bytes, sheet_name: str) -> list[list[str]]:
    with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rel_map = {el.attrib["Id"]: el.attrib["Target"] for el in rels}
        sst: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sst_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            t_tag = f"{{{XML_NS['m']}}}t"
            for si in sst_root.findall("m:si", XML_NS):
                sst.append("".join(t.text or "" for t in si.iter(t_tag)))
        target = None
        rid_key = f"{{{XML_NS['r']}}}id"
        for sh in wb.findall(".//m:sheets/m:sheet", XML_NS):
            if sh.attrib.get("name") == sheet_name:
                target = rel_map[sh.attrib[rid_key]].lstrip("/")
                if not target.startswith("xl/"):
                    target = "xl/" + target
                break
        require(target is not None, f"Sheet not found: {sheet_name!r}")
        root = ET.fromstring(zf.read(target))
        t_tag = f"{{{XML_NS['m']}}}t"
        rows_out: list[list[str]] = []
        for r_el in root.findall(".//m:sheetData/m:row", XML_NS):
            cells: dict[int, str] = {}
            next_ci = 0
            for c_el in r_el.findall("m:c", XML_NS):
                ref = c_el.attrib.get("r", "")
                ci = col_to_index(ref) if ref else next_ci
                next_ci = ci + 1
                ctype = c_el.attrib.get("t", "")
                v_el = c_el.find("m:v", XML_NS)
                is_el = c_el.find("m:is", XML_NS)
                if ctype == "s" and v_el is not None and v_el.text is not None:
                    val = sst[int(v_el.text)]
                elif ctype == "inlineStr" and is_el is not None:
                    val = "".join(t.text or "" for t in is_el.iter(t_tag))
                elif v_el is not None and v_el.text is not None:
                    val = v_el.text
                else:
                    val = ""
                cells[ci] = val
            width = (max(cells) + 1) if cells else 0
            rows_out.append([cells.get(i, "") for i in range(width)])
        return rows_out


def parse_dmy_iso(raw: str) -> str:
    m = DMY_RE.match(raw.strip())
    require(m is not None, f"Invalid DMY date: {raw!r}")
    return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()


def parse_typename(raw: str) -> tuple[int, str]:
    s = raw.strip()
    parts = s.split(None, 1)
    require(len(parts) == 2 and parts[0].isdigit(), f"Unexpected typeName format: {raw!r}")
    return int(parts[0]), parts[1].strip()


def is_valid_type_label(label: str) -> bool:
    low = label.strip().lower()
    if low in BAD_TYPES or "noise" in low:
        return False
    return True


def parse_gero2016(raw_bytes: bytes) -> tuple[list[dict], dict[str, int]]:
    rows = read_xlsx_sheet_bytes(raw_bytes, "ICI data")
    require(len(rows) >= 2, "GERO2016 ICI data sheet empty")
    hdr = [h.strip() for h in rows[0]]
    expected_hdr = ["codaNUM", "ICI1", "ICI2", "ICI3", "ICI4", "ICI5", "ICI6", "ICI7", "ICI8", "ICI9", "typeName", "Unit"]
    require(hdr[:12] == expected_hdr, f"Unexpected GERO2016 header: {hdr}")

    records: list[dict] = []
    seen_ids: set[int] = set()
    anomalies = Counter()
    anomalies["max_ici_columns"] = 9
    anomalies["structural_max_clicks"] = 10

    for idx, r in enumerate(rows[1:], 1):
        padded = r + [""] * max(0, 12 - len(r))
        cid_f = parse_finite_float(padded[0])
        require(cid_f is not None and cid_f == int(cid_f) and int(cid_f) >= 1, f"Bad codaNUM: {padded[0]!r}")
        cid = int(cid_f)
        require(cid not in seen_ids, f"Duplicate codaNUM: {cid}")
        seen_ids.add(cid)

        icis9 = [parse_finite_float(padded[k]) for k in range(1, 10)]
        n_type, type_label = parse_typename(padded[10])
        unit = padded[11].strip()
        require(unit in UNIT_TO_CLAN_S358G, f"Unexpected GERO2016 Unit: {unit!r}")

        has_neg = any(g < 0.0 for g in icis9)
        if has_neg:
            anomalies["negative_ici_rows"] += 1
        seen_zero = False
        interior_zero = False
        active_gaps: list[float] = []
        for g in icis9:
            if g == 0.0:
                seen_zero = True
            elif g > 0.0:
                if seen_zero:
                    interior_zero = True
                active_gaps.append(g)
        if interior_zero:
            anomalies["interior_zero_rows"] += 1
        if any(0.0 < g < MIN_GAP_S for g in active_gaps):
            anomalies["sub_15ms_rows"] += 1

        n_clicks = len(active_gaps) + 1
        if n_clicks != n_type:
            anomalies["nclicks_typename_mismatch_rows"] += 1
        anomalies["native_date_missing_rows"] += 1

        cv_lt5 = False
        max_ge_2p6 = False
        if not interior_zero and not has_neg and len(active_gaps) >= 2:
            mu = math.fsum(active_gaps) / len(active_gaps)
            if mu > TINY:
                var_pop = math.fsum((g - mu) ** 2 for g in active_gaps) / len(active_gaps)
                cv_pop = math.sqrt(var_pop) / mu
                if cv_pop < 0.05:
                    cv_lt5 = True
                    anomalies["cv_pop_lt_5pct_rows"] += 1
                    clan = UNIT_TO_CLAN_S358G[unit]
                    anomalies[f"cv_pop_lt_5pct_{clan}"] += 1
                    if type_label.lower() in REGULAR_LABELS:
                        anomalies["cv_pop_lt_5pct_regular_type"] += 1
                    else:
                        anomalies["cv_pop_lt_5pct_nonregular_type"] += 1
            mn = min(active_gaps)
            mx = max(active_gaps)
            if mn > 0.0 and mx >= 2.6 * mn:
                max_ge_2p6 = True
                anomalies["max_ge_2p6_min_rows"] += 1

        records.append({
            "row_idx": idx,
            "codaNUM": cid,
            "unit": unit,
            "clan_s358g": UNIT_TO_CLAN_S358G[unit],
            "type_raw": padded[10].strip(),
            "n_type": n_type,
            "type_label": type_label,
            "icis9": icis9,
            "gaps": active_gaps,
            "round6": tuple(round(g, 6) for g in active_gaps),
            "n_clicks": n_clicks,
            "has_neg": has_neg,
            "interior_zero": interior_zero,
            "cv_lt5": cv_lt5,
            "max_ge_2p6": max_ge_2p6,
        })

    # Internal duplicate checks
    seen_within: set[tuple[str, int, tuple[float, ...]]] = set()
    seen_across: set[tuple[int, tuple[float, ...]]] = set()
    kept_near: dict[tuple[str, int], list[list[float]]] = defaultdict(list)
    for rec in records:
        wk = (rec["unit"], rec["n_clicks"], rec["round6"])
        if wk in seen_within:
            anomalies["internal_exact_dup_within_unit"] += 1
        else:
            seen_within.add(wk)
        ak = (rec["n_clicks"], rec["round6"])
        if ak in seen_across:
            anomalies["internal_exact_dup_across_units"] += 1
        else:
            seen_across.add(ak)
        nk = (rec["unit"], rec["n_clicks"])
        gaps = rec["gaps"]
        if any(all(abs(a - b) < 0.002 for a, b in zip(gaps, old)) for old in kept_near[nk]):
            anomalies["internal_near_copy_2ms_within_unit"] += 1
        else:
            kept_near[nk].append(gaps)

    anomalies["total_rows"] = len(records)
    return records, dict(anomalies)


def parse_s01_dc(raw_bytes: bytes) -> list[dict]:
    text = raw_bytes.decode("utf-8-sig")
    out: list[dict] = []
    for line_no, r in enumerate(csv.DictReader(io.StringIO(text)), 2):
        cid = int(r["codaNUM2018"].strip())
        iso = parse_dmy_iso(r["Date"])
        nc = int(float(r["nClicks"].strip()))
        # Parse all 9 ICI slots, extract active gaps up to nc-1 (consistent with positive gaps)
        gaps: list[float] = []
        for k in range(1, min(nc, 10)):
            val = parse_finite_float(r.get(f"ICI{k}"), allow_blank=True)
            if val is not None and val > 0.0:
                gaps.append(val)
        out.append({
            "ref_idx": line_no,
            "codaNUM2018": cid,
            "date": iso,
            "year": int(iso[:4]),
            "n_clicks_col": nc,
            "n_clicks": len(gaps) + 1,
            "gaps": gaps,
            "round6": tuple(round(g, 6) for g in gaps),
            "coda_type": (r.get("CodaType") or "").strip(),
            "clan": (r.get("Clan") or "").strip(),
            "unit": (r.get("Unit") or "").strip(),
            "unit_num": (r.get("UnitNum") or "").strip(),
        })
    return out


def parse_s01_dlg(raw_bytes: bytes) -> list[dict]:
    text = raw_bytes.decode("utf-8-sig")
    out: list[dict] = []
    for line_no, r in enumerate(csv.DictReader(io.StringIO(text)), 2):
        nc = int(float(r["nClicks"].strip()))
        gaps: list[float] = []
        for k in range(1, nc):
            col = f"ICI{k}"
            if col in r:
                val = parse_finite_float(r.get(col), allow_blank=True)
                if val is not None and val > 0.0:
                    gaps.append(val)
        out.append({
            "ref_idx": line_no,
            "rec": (r.get("REC") or "").strip(),
            "n_clicks": len(gaps) + 1,
            "gaps": gaps,
            "round6": tuple(round(g, 6) for g in gaps),
        })
    return out


def parse_s28v(raw_bytes: bytes) -> tuple[list[dict], list[dict]]:
    full_rows = read_xlsx_sheet_bytes(raw_bytes, "FULL")
    require(len(full_rows) >= 2, "S28V FULL empty")
    fhdr = [h.strip() for h in full_rows[0]]
    i_sgu = fhdr.index("SGUnit")
    i_yr = fhdr.index("Year")
    i_loc = fhdr.index("LocName")
    i_nc = fhdr.index("NumClicks")
    i_ici1 = fhdr.index("ICI1")

    full_recs: list[dict] = []
    for idx, r in enumerate(full_rows[1:], 2):
        def getc(j: int) -> str:
            return r[j].strip() if j < len(r) else ""
        nc_f = parse_finite_float(getc(i_nc), allow_blank=True)
        nc_col = int(nc_f) if nc_f is not None else 0
        gaps: list[float] = []
        for k in range(40):
            s = getc(i_ici1 + k)
            if not s or s.lower() in {"na", "#n/a"}:
                continue
            v = parse_finite_float(s)
            if v > 0.0:
                gaps.append(v)
        full_recs.append({
            "sheet": "FULL",
            "ref_idx": idx,
            "sg_unit": getc(i_sgu),
            "year": getc(i_yr),
            "loc": getc(i_loc),
            "n_clicks_col": nc_col,
            "n_clicks": len(gaps) + 1,
            "gaps": gaps,
            "round6": tuple(round(g, 6) for g in gaps),
        })

    # Headerless 'less 25' sheet: col 2=SGUnit, col 5=Year, col 8=LocName, col 11=NumClicks, cols 13..52=ICI1..40
    l25_rows = read_xlsx_sheet_bytes(raw_bytes, "less 25")
    l25_recs: list[dict] = []
    for idx, r in enumerate(l25_rows, 1):
        def getc(j: int) -> str:
            return r[j].strip() if j < len(r) else ""
        nc_f = parse_finite_float(getc(11), allow_blank=True)
        nc_col = int(nc_f) if nc_f is not None else 0
        gaps = []
        for k in range(40):
            s = getc(13 + k)
            if not s or s.lower() in {"na", "#n/a"}:
                continue
            v = parse_finite_float(s)
            if v > 0.0:
                gaps.append(v)
        l25_recs.append({
            "sheet": "less25",
            "ref_idx": idx,
            "sg_unit": getc(2),
            "year": getc(5),
            "loc": getc(8),
            "n_clicks_col": nc_col,
            "n_clicks": len(gaps) + 1,
            "gaps": gaps,
            "round6": tuple(round(g, 6) for g in gaps),
        })
    return full_recs, l25_recs


def multiset_match_exact(gero: list[dict], refs: list[dict]) -> tuple[dict[int, dict], int]:
    """1-to-1 greedy multiset match on (n_clicks, round6) in ascending ref order. Also return set match count."""
    pool: dict[tuple[int, tuple[float, ...]], list[dict]] = defaultdict(list)
    for ref in refs:
        pool[(ref["n_clicks"], ref["round6"])].append(ref)
    cursors: dict[tuple[int, tuple[float, ...]], int] = defaultdict(int)
    matched: dict[int, dict] = {}
    set_matches = 0
    for rec in gero:
        key = (rec["n_clicks"], rec["round6"])
        if key in pool:
            set_matches += 1
            cur = cursors[key]
            if cur < len(pool[key]):
                matched[rec["codaNUM"]] = pool[key][cur]
                cursors[key] = cur + 1
    return matched, set_matches


def residual_tol_match(gero_unmatched: list[dict], unused_refs: list[dict], tol: float) -> dict[int, tuple[dict, float]]:
    """Greedy 1-to-1 residual matching within tol on identical n_clicks, ascending (max_diff, ref_idx)."""
    if not gero_unmatched or not unused_refs:
        return {}
    refs_by_n: dict[int, list[dict]] = defaultdict(list)
    for ref in unused_refs:
        refs_by_n[ref["n_clicks"]].append(ref)
    candidates: list[tuple[float, int, int, dict]] = []
    for rec in gero_unmatched:
        n = rec["n_clicks"]
        gaps = rec["gaps"]
        for ref in refs_by_n.get(n, ()):
            md = max(abs(a - b) for a, b in zip(gaps, ref["gaps"]))
            if md <= tol:
                candidates.append((md, ref["ref_idx"], rec["codaNUM"], ref))
    candidates.sort(key=lambda t: (t[0], t[1], t[2]))
    used_g: set[int] = set()
    used_r: set[int] = set()
    out: dict[int, tuple[dict, float]] = {}
    for md, ridx, cid, ref in candidates:
        if cid in used_g or ridx in used_r:
            continue
        used_g.add(cid)
        used_r.add(ridx)
        out[cid] = (ref, md)
    return out


def run_module_a(gero: list[dict], anomalies: dict[str, int], s01_dc: list[dict],
                 s01_dlg: list[dict], s28v_full: list[dict], s28v_l25: list[dict]) -> tuple[dict, list[str]]:
    lines: list[str] = []
    lines.append(f"modA.gero_rows {anomalies['total_rows']}")
    lines.append(f"modA.max_ici_columns {anomalies['max_ici_columns']}")
    lines.append(f"modA.structural_max_clicks {anomalies['structural_max_clicks']}")
    lines.append("modA.max_min_filter_applied false")
    for k in (
        "negative_ici_rows", "interior_zero_rows", "sub_15ms_rows",
        "nclicks_typename_mismatch_rows", "native_date_missing_rows",
        "cv_pop_lt_5pct_rows", "cv_pop_lt_5pct_EC1", "cv_pop_lt_5pct_EC2",
        "cv_pop_lt_5pct_regular_type", "cv_pop_lt_5pct_nonregular_type",
        "max_ge_2p6_min_rows",
        "internal_exact_dup_within_unit", "internal_exact_dup_across_units",
        "internal_near_copy_2ms_within_unit",
    ):
        lines.append(f"modA.anomaly.{k} {anomalies.get(k, 0)}")

    # 1. Direct ID alignment against S01_DC (codaNUM == codaNUM2018)
    s01_by_id = {r["codaNUM2018"]: r for r in s01_dc}
    direct_present = 0
    direct_n_match = 0
    direct_unit_bij = 0
    direct_le_1e9 = 0
    direct_le_1e6 = 0
    direct_le_1e4 = 0
    max_abs_diff = 0.0
    direct_map: dict[int, dict] = {}
    for rec in gero:
        cid = rec["codaNUM"]
        ref = s01_by_id.get(cid)
        if ref is None:
            continue
        direct_present += 1
        if ref["n_clicks"] == rec["n_clicks"]:
            direct_n_match += 1
            if (ref["clan"], ref["unit"]) == UNIT_TO_S01_EXPECTED[rec["unit"]]:
                direct_unit_bij += 1
            md = max(abs(a - b) for a, b in zip(rec["gaps"], ref["gaps"])) if rec["gaps"] else 0.0
            if md > max_abs_diff:
                max_abs_diff = md
            if md <= 1e-9:
                direct_le_1e9 += 1
            if md <= 1e-6:
                direct_le_1e6 += 1
            if md <= 1e-4:
                direct_le_1e4 += 1
                direct_map[cid] = ref
    lines.append(
        f"modA.direct_id_vs_s01 present={direct_present} n_match={direct_n_match} "
        f"unit_bijection={direct_unit_bij} le_1e9={direct_le_1e9} le_1e6={direct_le_1e6} "
        f"le_1e4={direct_le_1e4} max_abs_diff={fmt_float(max_abs_diff, 9)}"
    )

    # 2. Order-independent 1-to-1 multiset matches at round6 (1e-6 s)
    s01_pre = [r for r in s01_dc if r["year"] <= 2012]
    s01_post = [r for r in s01_dc if r["year"] >= 2014]
    s28v_all = s28v_full + s28v_l25
    m_s01_pre, set_s01_pre = multiset_match_exact(gero, s01_pre)
    m_s01_post, set_s01_post = multiset_match_exact(gero, s01_post)
    m_s01_all, set_s01_all = multiset_match_exact(gero, s01_dc)
    m_dlg, set_dlg = multiset_match_exact(gero, s01_dlg)
    m_s28_full, set_s28_full = multiset_match_exact(gero, s28v_full)
    m_s28_l25, set_s28_l25 = multiset_match_exact(gero, s28v_l25)
    m_s28_all, set_s28_all = multiset_match_exact(gero, s28v_all)
    m_union_exact, set_union_exact = multiset_match_exact(gero, s01_dc + s01_dlg + s28v_all)

    lines.append(f"modA.match_exact.s01_2005_2012 multiset={len(m_s01_pre)} set={set_s01_pre}")
    lines.append(f"modA.match_exact.s01_2014_2016 multiset={len(m_s01_post)} set={set_s01_post}")
    lines.append(f"modA.match_exact.s01_all multiset={len(m_s01_all)} set={set_s01_all}")
    lines.append(f"modA.match_exact.s01_dialogues multiset={len(m_dlg)} set={set_dlg}")
    lines.append(f"modA.match_exact.s28v_full multiset={len(m_s28_full)} set={set_s28_full}")
    lines.append(f"modA.match_exact.s28v_less25 multiset={len(m_s28_l25)} set={set_s28_l25}")
    lines.append(f"modA.match_exact.s28v_all multiset={len(m_s28_all)} set={set_s28_all}")
    lines.append(f"modA.match_exact.union_s01_s28v multiset={len(m_union_exact)} set={set_union_exact}")

    # Residual tolerance checks against S01_DC and against union (S01 + S28V)
    used_s01_refs = {ref["ref_idx"] for ref in m_s01_all.values()}
    rem_s01 = [rec for rec in gero if rec["codaNUM"] not in m_s01_all]
    unused_s01 = [r for r in s01_dc if r["ref_idx"] not in used_s01_refs]
    res_s01_1e4 = residual_tol_match(rem_s01, unused_s01, 1e-4)
    rem_s01_after = [rec for rec in rem_s01 if rec["codaNUM"] not in res_s01_1e4]
    used_s01_refs_2 = used_s01_refs | {ref["ref_idx"] for ref, _ in res_s01_1e4.values()}
    res_s01_2e3 = residual_tol_match(rem_s01_after, [r for r in s01_dc if r["ref_idx"] not in used_s01_refs_2], 2e-3)
    lines.append(f"modA.match_residual.s01_all tol_1e4={len(res_s01_1e4)} tol_2e3={len(res_s01_2e3)}")

    # S28V matched LocName and Year breakdown
    s28_locs = Counter(ref["loc"] or "BLANK" for ref in m_s28_all.values())
    s28_years = Counter(ref["year"] or "BLANK" for ref in m_s28_all.values())
    for loc, cnt in sorted(s28_locs.items()):
        lines.append(f"modA.s28v_matched_loc.{loc} {cnt}")
    for yr, cnt in sorted(s28_years.items()):
        lines.append(f"modA.s28v_matched_year.{yr} {cnt}")

    # Unit verification (>= 90% matched to S01_DC within 1e-4 s under unique (Clan, Unit))
    s01_match_map: dict[int, dict] = {}
    ambiguous_date_matches = 0
    for rec in gero:
        cid = rec["codaNUM"]
        if cid in direct_map:
            s01_match_map[cid] = direct_map[cid]
        elif cid in m_s01_all:
            s01_match_map[cid] = m_s01_all[cid]
            ambiguous_date_matches += 1
        elif cid in res_s01_1e4:
            s01_match_map[cid] = res_s01_1e4[cid][0]
            ambiguous_date_matches += 1

    by_unit = defaultdict(list)
    for rec in gero:
        by_unit[rec["unit"]].append(rec)

    verified_dom_units: set[str] = set()
    for u in sorted(by_unit, key=int):
        items = by_unit[u]
        matched_cu = Counter()
        for rec in items:
            ref = s01_match_map.get(rec["codaNUM"])
            if ref is not None:
                matched_cu[(ref["clan"], ref["unit"])] += 1
        top_cu, top_cnt = matched_cu.most_common(1)[0] if matched_cu else (("NA", "NA"), 0)
        frac = top_cnt / len(items)
        is_ver = frac >= 0.90
        if is_ver:
            verified_dom_units.add(u)
        lines.append(
            f"modA.unit.{u} rows={len(items)} s01_clan={top_cu[0]} s01_unit={top_cu[1]} "
            f"s01_matched={top_cnt} frac={fmt_float(frac, 6)} verified_dominica={str(is_ver).lower()}"
        )

    # Three-way partition of all 4,930 rows
    # Also check S28V Dominica/Caribbean match for rows not matched in S01
    dom_overlap: list[dict] = []
    dom_unmatched: list[dict] = []
    non_dom_novel: list[dict] = []
    for rec in gero:
        cid = rec["codaNUM"]
        u = rec["unit"]
        s01_ref = s01_match_map.get(cid)
        s28_ref = m_s28_all.get(cid)
        dlg_ref = m_dlg.get(cid)
        s28_dom_ok = (
            s28_ref is not None
            and s28_ref["loc"] in {"DOM", "CAR", ""}
            and s28_ref["sg_unit"] != ""
        )
        matched_dom = (s01_ref is not None) or (dlg_ref is not None) or s28_dom_ok
        enriched = dict(rec)
        if s01_ref is not None:
            enriched["date"] = s01_ref["date"]
            enriched["clan"] = s01_ref["clan"]
            enriched["s01_unit"] = s01_ref["unit"]
            enriched["s01_coda_type"] = s01_ref["coda_type"]
            enriched["s01_codaNUM2018"] = s01_ref["codaNUM2018"]
        else:
            enriched["date"] = None
            enriched["clan"] = rec["clan_s358g"]
            enriched["s01_unit"] = None
            enriched["s01_coda_type"] = ""
            enriched["s01_codaNUM2018"] = None

        if u in verified_dom_units:
            if matched_dom:
                enriched["partition"] = "DOMINICA_OVERLAP"
                dom_overlap.append(enriched)
            else:
                enriched["partition"] = "DOMINICA_NEW_OR_UNMATCHED"
                dom_unmatched.append(enriched)
        else:
            if matched_dom:
                enriched["partition"] = "DOMINICA_OVERLAP"
                dom_overlap.append(enriched)
            else:
                enriched["partition"] = "NON_DOMINICA_NOVEL"
                non_dom_novel.append(enriched)

    require(len(dom_overlap) + len(dom_unmatched) + len(non_dom_novel) == len(gero), "Partition sum mismatch")
    lines.append(f"modA.partition.DOMINICA_OVERLAP {len(dom_overlap)}")
    lines.append(f"modA.partition.DOMINICA_NEW_OR_UNMATCHED {len(dom_unmatched)}")
    lines.append(f"modA.partition.NON_DOMINICA_NOVEL {len(non_dom_novel)}")
    lines.append(f"modA.ambiguous_date_matches {ambiguous_date_matches}")
    lines.append(f"modA.inherited_s01_dates {len({r['date'] for r in dom_overlap if r['date']})}")

    # Module A verdict
    if len(non_dom_novel) == 0 and len(dom_unmatched) == 0:
        verdict_a = "COMPLETE_OVERLAP_WITH_S01_2005_2012"
    elif len(non_dom_novel) == 0:
        verdict_a = "PARTIAL_OVERLAP_WITH_RESIDUAL"
    else:
        verdict_a = "CONTAINS_NOVEL_NON_DOMINICA_COHORTS"
    lines.append(f"modA.verdict {verdict_a}")

    # 3.4 Coda-type reclassification audit (GERO2016 type_label vs S01_DC CodaType)
    paired_typed = [r for r in dom_overlap if r["s01_codaNUM2018"] is not None]
    exact_ci = 0
    gero_noise_to_s01_named = 0
    gero_named_to_s01_noise = 0
    both_noise = 0
    named_changed = 0
    reclass_pairs = Counter()
    for r in paired_typed:
        g_lbl = r["type_label"]
        s_lbl = r["s01_coda_type"]
        g_is_noise = not is_valid_type_label(g_lbl)
        s_is_noise = not is_valid_type_label(s_lbl)
        if g_lbl.lower() == s_lbl.lower():
            exact_ci += 1
        else:
            reclass_pairs[(f"{r['n_clicks']}:{g_lbl}", s_lbl)] += 1
        if g_is_noise and s_is_noise:
            both_noise += 1
        elif g_is_noise and not s_is_noise:
            gero_noise_to_s01_named += 1
        elif not g_is_noise and s_is_noise:
            gero_named_to_s01_noise += 1
        elif g_lbl.lower() != s_lbl.lower():
            named_changed += 1

    lines.append(
        f"modA.type_drift paired={len(paired_typed)} exact_ci_match={exact_ci} "
        f"exact_ci_rate={fmt_float(exact_ci / len(paired_typed) if paired_typed else None, 6)} "
        f"both_noise={both_noise} gero_noise_to_s01_named={gero_noise_to_s01_named} "
        f"gero_named_to_s01_noise={gero_named_to_s01_noise} named_to_other_named={named_changed}"
    )
    for rank, ((g_tok, s_tok), cnt) in enumerate(reclass_pairs.most_common(12), 1):
        lines.append(f"modA.type_drift_top.{rank} gero={g_tok} s01={s_tok} count={cnt}")

    return {
        "verdict_a": verdict_a,
        "dom_overlap": dom_overlap,
        "dom_unmatched": dom_unmatched,
        "non_dom_novel": non_dom_novel,
    }, lines


# ---------------- Statistical Primitives ----------------

def quantile_linear(sorted_vals: list[float], q: float) -> float:
    require(len(sorted_vals) > 0, "Empty quantile input")
    pos = q * (len(sorted_vals) - 1)
    lo = int(pos)
    hi = min(lo + 1, len(sorted_vals) - 1)
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (pos - lo)


def corr_from_sums(sxx: float, syy: float, sxy: float) -> float | None:
    if sxx <= TINY or syy <= TINY:
        return None
    return sxy / math.sqrt(sxx * syy)


def bootstrap_ci(vectors: list[tuple[float, ...]], stat_fn, seed: int) -> tuple[float | None, float | None, int]:
    if not vectors:
        return None, None, 0
    rng = random.Random(seed)
    n = len(vectors)
    k = len(vectors[0])
    draws: list[float] = []
    for _ in range(BOOT_B):
        acc = [0.0] * k
        for _ in range(n):
            v = vectors[rng.randrange(n)]
            for j in range(k):
                acc[j] += v[j]
        val = stat_fn(acc)
        if val is not None:
            draws.append(val)
    if not draws:
        return None, None, 0
    draws.sort()
    return quantile_linear(draws, 0.025), quantile_linear(draws, 0.975), len(draws)


def perm_p_within_cells(cells: dict[tuple, list[tuple[float, float]]], r_obs: float, seed: int) -> float | None:
    groups: list[tuple[list[float], list[float]]] = []
    for key in sorted(cells):
        pts = cells[key]
        if len(pts) < 2:
            continue
        mx = math.fsum(p[0] for p in pts) / len(pts)
        my = math.fsum(p[1] for p in pts) / len(pts)
        groups.append(([p[0] - mx for p in pts], [p[1] - my for p in pts]))
    sxx = math.fsum(sumprod(xs, xs) for xs, _ in groups)
    syy = math.fsum(sumprod(ys, ys) for _, ys in groups)
    if sxx <= TINY or syy <= TINY:
        return None
    denom = math.sqrt(sxx * syy)
    rng = random.Random(seed)
    hits = 0
    bar = abs(r_obs) - TINY
    for _ in range(PERM_P):
        sxy = 0.0
        for xs, ys in groups:
            shuf = ys[:]
            rng.shuffle(shuf)
            sxy += sumprod(xs, shuf)
        if abs(sxy / denom) >= bar:
            hits += 1
    return (1 + hits) / (PERM_P + 1)


def filter_module_b_rows(raw_rows: list[dict], cluster_fn) -> tuple[list[tuple[str, int, list[float], str]], int, int]:
    """Return ([(cluster, n, gaps, type_label)], dropped_inelig, dropped_dup)."""
    kept: list[tuple[str, int, list[float], str]] = []
    seen: set[tuple[str, int, tuple[float, ...]]] = set()
    dropped_inelig = 0
    dropped_dup = 0
    for rec in raw_rows:
        cl = cluster_fn(rec)
        if cl is None or rec["interior_zero"] or rec["has_neg"]:
            dropped_inelig += 1
            continue
        n = rec["n_clicks"]
        gaps = rec["gaps"]
        if not (MIN_N <= n <= MAX_N) or any(g < MIN_GAP_S for g in gaps):
            dropped_inelig += 1
            continue
        key = (cl, n, rec["round6"])
        if key in seen:
            dropped_dup += 1
            continue
        seen.add(key)
        kept.append((cl, n, gaps, rec["type_label"]))
    return kept, dropped_inelig, dropped_dup


def eval_t5076_core(rows: list[tuple[str, int, list[float], str]]) -> dict:
    """Evaluate T-5076 within-(cluster, n) r, beta, LODO R^2 (skip on zero training Sxx), and uncond."""
    cells: dict[tuple[str, int], list[tuple[float, float]]] = defaultdict(list)
    by_cl_uncond: dict[str, list[tuple[float, float]]] = defaultdict(list)
    by_cl_nlink: dict[str, list[tuple[float, float]]] = defaultdict(list)

    for cl, n, gaps, _ in rows:
        x = math.log(gaps[0])
        y = math.log(math.fsum(gaps[1:]))
        cells[(cl, n)].append((x, y))
        by_cl_uncond[cl].append((x, y))
        by_cl_nlink[cl].append((x, math.log(n - 1)))

    # Cell summary
    cstats: dict[tuple[str, int], tuple[int, float, float, float, float, float]] = {}
    for key, pts in cells.items():
        k = len(pts)
        mx = math.fsum(p[0] for p in pts) / k
        my = math.fsum(p[1] for p in pts) / k
        dx = [p[0] - mx for p in pts]
        dy = [p[1] - my for p in pts]
        cstats[key] = (k, mx, my, sumprod(dx, dx), sumprod(dy, dy), sumprod(dx, dy))

    by_cl_mom: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0, 0.0, 0])
    for (cl, _), (k, _, _, sxx, syy, sxy) in cstats.items():
        if k >= 2:
            t = by_cl_mom[cl]
            t[0] += sxx
            t[1] += syy
            t[2] += sxy
            t[3] += k

    sorted_cls = sorted(by_cl_mom)
    usable_cls = [cl for cl in sorted_cls if by_cl_mom[cl][0] > TINY]
    codas_usable = sum(int(by_cl_mom[cl][3]) for cl in usable_cls)
    tot_sxx = math.fsum(by_cl_mom[cl][0] for cl in sorted_cls)
    tot_syy = math.fsum(by_cl_mom[cl][1] for cl in sorted_cls)
    tot_sxy = math.fsum(by_cl_mom[cl][2] for cl in sorted_cls)
    r_obs = corr_from_sums(tot_sxx, tot_syy, tot_sxy)
    beta_obs = (tot_sxy / tot_sxx) if tot_sxx > TINY else None

    # Conditioned LODO with explicit zero-variance skip rule
    all_clusters = sorted({cl for cl, _ in cstats})
    lodo_e0_by_cl: dict[str, float] = {}
    lodo_e1_by_cl: dict[str, float] = {}
    lodo_scored = 0
    lodo_skipped_zero_var = 0
    for held in all_clusters:
        train_n: dict[int, list[float]] = defaultdict(lambda: [0, 0.0, 0.0])
        tr_sxx = 0.0
        tr_sxy = 0.0
        for (cl, n), (k, mx, my, cxx, _, cxy) in cstats.items():
            if cl == held:
                continue
            tn = train_n[n]
            tn[0] += k
            tn[1] += k * mx
            tn[2] += k * my
            if k >= 2:
                tr_sxx += cxx
                tr_sxy += cxy
        if tr_sxx <= TINY:
            lodo_skipped_zero_var += 1
            continue
        b = tr_sxy / tr_sxx
        ce0 = 0.0
        ce1 = 0.0
        csc = 0
        for (cl, n), (k, mx, my, cxx, cyy, cxy) in cstats.items():
            if cl != held:
                continue
            tn = train_n.get(n)
            if tn is None or tn[0] < 2:
                continue
            ax = tn[1] / tn[0]
            ay = tn[2] / tn[0]
            ce0 += cyy + k * (my - ay) ** 2
            ce1 += cyy - 2.0 * b * cxy + b * b * cxx + k * (my - ay - b * (mx - ax)) ** 2
            csc += k
        if csc > 0:
            lodo_e0_by_cl[held] = ce0
            lodo_e1_by_cl[held] = ce1
            lodo_scored += csc

    tot_e0 = math.fsum(lodo_e0_by_cl.values())
    tot_e1 = math.fsum(lodo_e1_by_cl.values())
    r2_lodo = (1.0 - tot_e1 / tot_e0) if (lodo_scored > 0 and tot_e0 > TINY) else None

    # Unconditioned within-cluster r and LODO (also skip on zero training Sxx or tr_n < 2)
    ustats: dict[str, tuple[int, float, float, float, float, float]] = {}
    for cl, pts in by_cl_uncond.items():
        k = len(pts)
        mx = math.fsum(p[0] for p in pts) / k
        my = math.fsum(p[1] for p in pts) / k
        dx = [p[0] - mx for p in pts]
        dy = [p[1] - my for p in pts]
        ustats[cl] = (k, mx, my, sumprod(dx, dx), sumprod(dy, dy), sumprod(dx, dy))
    u_cls = sorted(cl for cl, v in ustats.items() if v[0] >= 2)
    u_sxx = math.fsum(ustats[cl][3] for cl in u_cls)
    u_syy = math.fsum(ustats[cl][4] for cl in u_cls)
    u_sxy = math.fsum(ustats[cl][5] for cl in u_cls)
    r_uncond = corr_from_sums(u_sxx, u_syy, u_sxy)

    ue0_tot = 0.0
    ue1_tot = 0.0
    u_scored = 0
    u_skipped_zero_var = 0
    for held in sorted(ustats):
        tr_n = 0
        tr_sx = 0.0
        tr_sy = 0.0
        tr_sxx = 0.0
        tr_sxy = 0.0
        for cl, (k, mx, my, cxx, _, cxy) in ustats.items():
            if cl == held:
                continue
            tr_n += k
            tr_sx += k * mx
            tr_sy += k * my
            if k >= 2:
                tr_sxx += cxx
                tr_sxy += cxy
        if tr_n < 2 or tr_sxx <= TINY:
            u_skipped_zero_var += 1
            continue
        b = tr_sxy / tr_sxx
        ax = tr_sx / tr_n
        ay = tr_sy / tr_n
        k, mx, my, cxx, cyy, cxy = ustats[held]
        ue0_tot += cyy + k * (my - ay) ** 2
        ue1_tot += cyy - 2.0 * b * cxy + b * b * cxx + k * (my - ay - b * (mx - ax)) ** 2
        u_scored += k
    r2_uncond = (1.0 - ue1_tot / ue0_tot) if (u_scored > 0 and ue0_tot > TINY) else None

    # r(ln(ICI1), ln(n-1)) within cluster
    nl_sxx = nl_syy = nl_sxy = 0.0
    for cl, pts in by_cl_nlink.items():
        if len(pts) < 2:
            continue
        mx = math.fsum(p[0] for p in pts) / len(pts)
        my = math.fsum(p[1] for p in pts) / len(pts)
        dx = [p[0] - mx for p in pts]
        dy = [p[1] - my for p in pts]
        nl_sxx += sumprod(dx, dx)
        nl_syy += sumprod(dy, dy)
        nl_sxy += sumprod(dx, dy)
    r_x_n = corr_from_sums(nl_sxx, nl_syy, nl_sxy)

    qualifies = (len(usable_cls) >= MIN_CLUSTERS_B and codas_usable >= MIN_CODAS_B
                 and r_obs is not None and r2_lodo is not None)
    bar_status = "CANNOT_TELL" if not qualifies else ("PASS" if (r_obs >= BAR_R and r2_lodo >= BAR_R2) else "FAIL")

    return {
        "n_rows": len(rows),
        "n_clusters_total": len(all_clusters),
        "n_usable_clusters": len(usable_cls),
        "codas_usable": codas_usable,
        "r": r_obs,
        "beta": beta_obs,
        "r2_lodo": r2_lodo,
        "lodo_scored": lodo_scored,
        "lodo_skipped_zero_var": lodo_skipped_zero_var,
        "r_uncond": r_uncond,
        "r2_uncond": r2_uncond,
        "u_skipped_zero_var": u_skipped_zero_var,
        "r_x_ln_nminus1": r_x_n,
        "qualifies": qualifies,
        "bar_status": bar_status,
        "cells": cells,
        "r_boot_vecs": [(by_cl_mom[cl][0], by_cl_mom[cl][1], by_cl_mom[cl][2]) for cl in sorted_cls],
        "r2_boot_vecs": [(lodo_e0_by_cl[cl], lodo_e1_by_cl[cl]) for cl in sorted(lodo_e0_by_cl)],
        "u_boot_vecs": [(ustats[cl][3], ustats[cl][4], ustats[cl][5]) for cl in u_cls],
    }


def run_module_b_cohort(label: str, raw_rows: list[dict], cluster_fn, is_spent_control: bool) -> tuple[dict, list[str]]:
    lines: list[str] = []
    rows, drop_inelig, drop_dup = filter_module_b_rows(raw_rows, cluster_fn)
    core = eval_t5076_core(rows)

    r_lo, r_hi, r_vd = bootstrap_ci(core["r_boot_vecs"], lambda a: corr_from_sums(a[0], a[1], a[2]), SEED_B_BOOT)
    r2_lo, r2_hi, r2_vd = bootstrap_ci(
        core["r2_boot_vecs"], lambda a: (1.0 - a[1] / a[0]) if a[0] > TINY else None, SEED_B_BOOT
    )
    ru_lo, ru_hi, ru_vd = bootstrap_ci(core["u_boot_vecs"], lambda a: corr_from_sums(a[0], a[1], a[2]), SEED_B_BOOT)
    p_perm = perm_p_within_cells(core["cells"], core["r"], SEED_B_PERM) if core["r"] is not None else None

    # Largest-cluster drop sensitivity
    if rows:
        cl_counts = Counter(r[0] for r in rows)
        biggest_cl = min(cl_counts, key=lambda c: (-cl_counts[c], c))
        biggest_n = cl_counts[biggest_cl]
        no_big = eval_t5076_core([r for r in rows if r[0] != biggest_cl])
    else:
        biggest_cl, biggest_n = "NA", 0
        no_big = {"r": None, "r2_lodo": None, "bar_status": "CANNOT_TELL"}

    if len(raw_rows) == 0:
        verdict = "NO_NOVEL_DATA"
    elif is_spent_control:
        verdict = f"DESCRIPTIVE_CONTROL_SPENT_S01_{core['bar_status']}"
    else:
        verdict = core["bar_status"]

    lines.append(
        f"modB.{label}.intake raw={len(raw_rows)} drop_inelig={drop_inelig} drop_dup={drop_dup} "
        f"kept={core['n_rows']} clusters_total={core['n_clusters_total']} "
        f"usable_clusters={core['n_usable_clusters']} codas_usable={core['codas_usable']}"
    )
    lines.append(
        f"modB.{label}.primary r={fmt_float(core['r'])} r_ci95={fmt_float(r_lo)},{fmt_float(r_hi)} "
        f"r_boot_valid={r_vd} beta={fmt_float(core['beta'])} p_perm={fmt_float(p_perm)} "
        f"r2_lodo={fmt_float(core['r2_lodo'])} r2_ci95={fmt_float(r2_lo)},{fmt_float(r2_hi)} "
        f"r2_boot_valid={r2_vd} lodo_scored={core['lodo_scored']} "
        f"lodo_skipped_zero_var={core['lodo_skipped_zero_var']}"
    )
    lines.append(
        f"modB.{label}.uncond r_uncond={fmt_float(core['r_uncond'])} "
        f"r_uncond_ci95={fmt_float(ru_lo)},{fmt_float(ru_hi)} ru_boot_valid={ru_vd} "
        f"r2_uncond={fmt_float(core['r2_uncond'])} u_skipped_zero_var={core['u_skipped_zero_var']} "
        f"r_x_ln_nminus1={fmt_float(core['r_x_ln_nminus1'])}"
    )
    lines.append(
        f"modB.{label}.drop_largest cluster={biggest_cl} dropped={biggest_n} "
        f"r={fmt_float(no_big['r'])} r2_lodo={fmt_float(no_big['r2_lodo'])} status={no_big['bar_status']}"
    )
    lines.append(f"modB.{label}.verdict {verdict}")

    core["verdict"] = verdict
    return core, lines


# ---------------- Module C1: #5649 Five-Click Rhythm Bands + Besag-Clifford ----------------

def band_of_gaps(g: list[float]) -> str:
    ratio = (g[0] + g[1]) / (g[2] + g[3])
    for name in ("left", "middle", "right"):
        lo, hi = BAND_EDGES_LIN[name]
        if lo <= ratio < hi:
            return name
    return "outside"


def filter_5click_rows(raw_rows: list[dict], cluster_fn, near_copy_2ms: bool = False) -> list[tuple[str, int, str, list[float]]]:
    """Return [(cluster, codaNUM, band, gaps4)] in deterministic order."""
    seen_exact: set[tuple[str, tuple[float, ...]]] = set()
    kept_near: dict[str, list[list[float]]] = defaultdict(list)
    out: list[tuple[str, int, str, list[float]]] = []
    for rec in raw_rows:
        cl = cluster_fn(rec)
        if cl is None or rec["interior_zero"] or rec["has_neg"] or rec["n_clicks"] != 5:
            continue
        g = rec["gaps"]
        if any(v <= MIN_GAP_S for v in g):
            continue
        ek = (cl, rec["round6"])
        if ek in seen_exact:
            continue
        seen_exact.add(ek)
        if near_copy_2ms:
            if any(all(abs(a - b) < 0.002 for a, b in zip(g, old)) for old in kept_near[cl]):
                continue
            kept_near[cl].append(g)
        out.append((cl, rec["codaNUM"], band_of_gaps(g), g))
    return out


class BandModel:
    """Fast pure-stdlib scorer and exact Besag-Clifford sampler for one 5-click rhythm band."""

    def __init__(self, band_name: str, rows: list[tuple[str, int, list[float]]],
                 dur_cut: tuple[float, bool] | None = None):
        ordered = sorted(rows, key=lambda r: (r[0], r[1]))
        self.band_name = band_name
        self.lo, self.hi = BAND_EDGES_LIN[band_name]
        self.dur_cut = dur_cut  # (median_dur, is_upper)
        self.n = len(ordered)
        self.g0 = [r[2][0] for r in ordered]
        self.g1 = [r[2][1] for r in ordered]
        self.g23 = [r[2][2] + r[2][3] for r in ordered]
        self.x = [math.log(v) for v in self.g0]
        self.y = [math.log(a + b) for a, b in zip(self.g1, self.g23)]

        cl_members: dict[str, list[int]] = defaultdict(list)
        for i, r in enumerate(ordered):
            cl_members[r[0]].append(i)
        self.clusters = sorted(cl_members)
        self.members = [cl_members[c] for c in self.clusters]
        self.sizes = [len(m) for m in self.members]
        self.mx = [math.fsum(self.x[i] for i in mem) / len(mem) for mem in self.members]
        self.my = [math.fsum(self.y[i] for i in mem) / len(mem) for mem in self.members]
        self.dx = [0.0] * self.n
        self.sxx: list[float] = []
        self.syy: list[float] = []
        for c_idx, mem in enumerate(self.members):
            mxc = self.mx[c_idx]
            myc = self.my[c_idx]
            sxxc = 0.0
            syyc = 0.0
            for i in mem:
                dxi = self.x[i] - mxc
                dyi = self.y[i] - myc
                self.dx[i] = dxi
                sxxc += dxi * dxi
                syyc += dyi * dyi
            self.sxx.append(sxxc if len(mem) >= 2 else 0.0)
            self.syy.append(syyc)

        # Precompute fixed LODO quantities per cluster (explicit zero-variance skip rule)
        tot_n = sum(self.sizes)
        tot_sx = math.fsum(m * v for m, v in zip(self.sizes, self.mx))
        tot_sy = math.fsum(m * v for m, v in zip(self.sizes, self.my))
        tot_sxx = math.fsum(self.sxx)

        self.lodo_active: list[bool] = []
        self.tr_sxx: list[float] = []
        self.e0: list[float] = []
        self.cross_shift: list[float] = []
        self.b2_coeff: list[float] = []
        self.lodo_skipped_zero_var = 0
        self.lodo_scored = 0
        for d in range(len(self.clusters)):
            tr_n = tot_n - self.sizes[d]
            tsxx = tot_sxx - self.sxx[d]
            if tr_n < 2 or tsxx <= TINY:
                self.lodo_active.append(False)
                self.tr_sxx.append(0.0)
                self.e0.append(0.0)
                self.cross_shift.append(0.0)
                self.b2_coeff.append(0.0)
                self.lodo_skipped_zero_var += 1
                continue
            ax = (tot_sx - self.sizes[d] * self.mx[d]) / tr_n
            ay = (tot_sy - self.sizes[d] * self.my[d]) / tr_n
            m = self.sizes[d]
            e0d = self.syy[d] + m * (self.my[d] - ay) ** 2
            self.lodo_active.append(True)
            self.tr_sxx.append(tsxx)
            self.e0.append(e0d)
            self.cross_shift.append(m * (self.my[d] - ay) * (self.mx[d] - ax))
            self.b2_coeff.append(self.sxx[d] + m * (self.mx[d] - ax) ** 2)
            self.lodo_scored += m

        self.tot_e0 = math.fsum(self.e0)
        self.tot_sxx_paired = tot_sxx
        self.tot_syy_paired = math.fsum(self.syy[d] for d in range(len(self.clusters)) if self.sizes[d] >= 2)
        self.r_denom = math.sqrt(self.tot_sxx_paired * self.tot_syy_paired) if (
            self.tot_sxx_paired > TINY and self.tot_syy_paired > TINY
        ) else 0.0

        # Verify every observed row lies inside the band (and half-cut if active)
        for i in range(self.n):
            require(self.fits(i, i), f"Observed coda outside band {band_name} at idx {i}")

    def usable_counts(self) -> tuple[int, int]:
        used = [d for d in range(len(self.clusters)) if self.sxx[d] > TINY]
        return len(used), sum(self.sizes[d] for d in used)

    def fits(self, head: int, tail: int) -> bool:
        s12 = self.g0[head] + self.g1[tail]
        g23 = self.g23[tail]
        ratio = s12 / g23
        if not (self.lo <= ratio < self.hi):
            return False
        if self.dur_cut is not None:
            med, is_upper = self.dur_cut
            dur = s12 + g23
            if is_upper:
                return dur > med
            return dur <= med
        return True

    def score_state(self, state: list[int]) -> tuple[float | None, float | None, list[float]]:
        y = self.y
        dx = self.dx
        n_cl = len(self.clusters)
        cross = [0.0] * n_cl
        tot_cross = 0.0
        for d in range(n_cl):
            if self.sizes[d] < 2:
                continue
            s = 0.0
            for i in self.members[d]:
                s += dx[i] * y[state[i]]
            cross[d] = s
            tot_cross += s

        e1_list = [0.0] * n_cl
        tot_e1 = 0.0
        for d in range(n_cl):
            if not self.lodo_active[d]:
                continue
            b = (tot_cross - cross[d]) / self.tr_sxx[d]
            sxy_d = cross[d] + self.cross_shift[d]
            e1d = self.e0[d] - 2.0 * b * sxy_d + b * b * self.b2_coeff[d]
            e1_list[d] = e1d
            tot_e1 += e1d

        r2 = (1.0 - tot_e1 / self.tot_e0) if self.tot_e0 > TINY else None
        r = (tot_cross / self.r_denom) if self.r_denom > TINY else None
        return r2, r, e1_list

    def run_sweeps(self, state: list[int], n_sweeps: int, rng: random.Random) -> tuple[int, int]:
        g0 = self.g0
        g1 = self.g1
        g23 = self.g23
        lo = self.lo
        hi = self.hi
        dur_cut = self.dur_cut
        multi = [mem for mem in self.members if len(mem) >= 2]
        made = 0
        offered = 0
        rand = rng.random
        shuf = rng.shuffle

        if dur_cut is None:
            for _ in range(n_sweeps):
                for mem in multi:
                    order = mem[:]
                    shuf(order)
                    it = iter(order)
                    for i, j in zip(it, it):
                        if rand() < 0.5:
                            offered += 1
                            ti = state[i]
                            tj = state[j]
                            if lo <= (g0[i] + g1[tj]) / g23[tj] < hi and lo <= (g0[j] + g1[ti]) / g23[ti] < hi:
                                state[i] = tj
                                state[j] = ti
                                made += 1
        else:
            med, is_upper = dur_cut
            for _ in range(n_sweeps):
                for mem in multi:
                    order = mem[:]
                    shuf(order)
                    it = iter(order)
                    for i, j in zip(it, it):
                        if rand() < 0.5:
                            offered += 1
                            ti = state[i]
                            tj = state[j]
                            s1 = g0[i] + g1[tj]
                            b1 = g23[tj]
                            if lo <= s1 / b1 < hi and ((s1 + b1 > med) if is_upper else (s1 + b1 <= med)):
                                s2 = g0[j] + g1[ti]
                                b2 = g23[ti]
                                if lo <= s2 / b2 < hi and ((s2 + b2 > med) if is_upper else (s2 + b2 <= med)):
                                    state[i] = tj
                                    state[j] = ti
                                    made += 1
        return made, offered

    def besag_clifford(self, sweeps: int, n_null: int, seed: int) -> dict:
        obs_state = list(range(self.n))
        r2_obs, r_obs, obs_e1 = self.score_state(obs_state)
        rng = random.Random(seed)
        z_state = obs_state[:]
        self.run_sweeps(z_state, sweeps, rng)

        null_r2: list[float] = []
        null_r: list[float] = []
        sum_ne1 = [0.0] * len(self.clusters)
        made_tot = 0
        off_tot = 0
        for _ in range(n_null):
            st = z_state[:]
            m, o = self.run_sweeps(st, sweeps, rng)
            made_tot += m
            off_tot += o
            nr2, nr, ne1 = self.score_state(st)
            if nr2 is not None:
                null_r2.append(nr2)
            if nr is not None:
                null_r.append(nr)
            for d in range(len(self.clusters)):
                sum_ne1[d] += ne1[d]

        require(len(null_r2) == n_null and r2_obs is not None, "Undefined null R^2 in Besag-Clifford")
        p_bc = (1 + sum(1 for v in null_r2 if v >= r2_obs - TINY)) / (n_null + 1)
        sr2 = sorted(null_r2)
        sr = sorted(null_r)
        med_r2 = quantile_linear(sr2, 0.50)
        p95_r2 = quantile_linear(sr2, 0.95)
        med_r = quantile_linear(sr, 0.50) if sr else None
        p95_r = quantile_linear(sr, 0.95) if sr else None
        mean_ne1 = [v / n_null for v in sum_ne1]
        swap_rate = (made_tot / off_tot) if off_tot > 0 else 0.0
        return {
            "r2": r2_obs,
            "r": r_obs,
            "p_bc": p_bc,
            "null_r2_median": med_r2,
            "null_r2_p95": p95_r2,
            "r2_excess": r2_obs - med_r2,
            "null_r_median": med_r,
            "null_r_p95": p95_r,
            "swap_rate": swap_rate,
            "obs_e1": obs_e1,
            "mean_ne1": mean_ne1,
        }


def band_alone_decomp(rows5: list[tuple[str, int, str, list[float]]]) -> dict[str, float | None]:
    """Held-cluster R^2 on all 5-click codas against one training mean (exact #5649)."""
    data = [(cl, band, math.log(g[0]), math.log(math.fsum(g[1:]))) for cl, _, band, g in rows5]
    clusters = sorted({d[0] for d in data})
    if len(clusters) < 2:
        return {k: None for k in ("band_mean", "first_gap", "band_mean_plus_first_gap", "first_gap_over_band_mean")}
    sse = defaultdict(float)
    for held in clusters:
        train = [c for c in data if c[0] != held]
        test_rows = [c for c in data if c[0] == held]
        for label, keyfn in (("one", lambda c: ""), ("band", lambda c: c[1])):
            groups: dict[str, list] = defaultdict(list)
            cells: dict[tuple[str, str], list] = defaultdict(list)
            for c in train:
                groups[keyfn(c)].append(c)
                cells[(c[0], keyfn(c))].append(c)
            means = {
                g: (math.fsum(c[2] for c in v) / len(v), math.fsum(c[3] for c in v) / len(v))
                for g, v in groups.items()
            }
            sxx = 0.0
            sxy = 0.0
            for v in cells.values():
                if len(v) < 2:
                    continue
                mx = math.fsum(c[2] for c in v) / len(v)
                my = math.fsum(c[3] for c in v) / len(v)
                sxx += math.fsum((c[2] - mx) ** 2 for c in v)
                sxy += math.fsum((c[2] - mx) * (c[3] - my) for c in v)
            if sxx <= TINY:
                continue
            b = sxy / sxx
            for c in test_rows:
                gk = keyfn(c)
                if gk not in means:
                    continue
                mx, my = means[gk]
                sse[label] += (c[3] - my) ** 2
                sse[label + "+gap"] += (c[3] - my - b * (c[2] - mx)) ** 2
    if sse["one"] <= TINY or sse["band"] <= TINY:
        return {k: None for k in ("band_mean", "first_gap", "band_mean_plus_first_gap", "first_gap_over_band_mean")}
    return {
        "band_mean": 1.0 - sse["band"] / sse["one"],
        "first_gap": 1.0 - sse["one+gap"] / sse["one"],
        "band_mean_plus_first_gap": 1.0 - sse["band+gap"] / sse["one"],
        "first_gap_over_band_mean": 1.0 - sse["band+gap"] / sse["band"],
    }


def run_module_c1_cohort(label: str, raw_rows: list[dict], cluster_fn, is_spent_control: bool) -> tuple[dict, list[str]]:
    lines: list[str] = []
    rows5 = filter_5click_rows(raw_rows, cluster_fn, near_copy_2ms=False)
    rows5_nc = filter_5click_rows(raw_rows, cluster_fn, near_copy_2ms=True)
    bcounts = Counter(r[2] for r in rows5)
    bcounts_nc = Counter(r[2] for r in rows5_nc)
    lines.append(
        f"modC1.{label}.counts total5={len(rows5)} left={bcounts['left']} middle={bcounts['middle']} "
        f"right={bcounts['right']} outside={bcounts['outside']} "
        f"near2ms_total5={len(rows5_nc)} near2ms_left={bcounts_nc['left']} "
        f"near2ms_middle={bcounts_nc['middle']} near2ms_right={bcounts_nc['right']}"
    )

    ba = band_alone_decomp(rows5)
    lines.append(
        f"modC1.{label}.band_alone band_mean={fmt_float(ba['band_mean'])} "
        f"first_gap={fmt_float(ba['first_gap'])} "
        f"band_mean_plus_first_gap={fmt_float(ba['band_mean_plus_first_gap'])} "
        f"first_gap_over_band_mean={fmt_float(ba['first_gap_over_band_mean'])}"
    )

    band_results: dict[str, dict] = {}
    for bname in ("left", "middle", "right"):
        brows = [(r[0], r[1], r[3]) for r in rows5 if r[2] == bname]
        if not brows:
            lines.append(f"modC1.{label}.{bname}.status NO_DATA usable_clusters=0 codas_usable=0")
            band_results[bname] = {"qualifies": False, "status": "NO_DATA"}
            continue
        bm = BandModel(bname, brows)
        u_cl, u_co = bm.usable_counts()
        qualifies = (u_cl >= MIN_CLUSTERS_C and u_co >= MIN_CODAS_C and bm.tot_e0 > TINY)
        if not qualifies:
            lines.append(
                f"modC1.{label}.{bname}.status TOO_FEW rows={bm.n} usable_clusters={u_cl} "
                f"codas_usable={u_co} lodo_skipped_zero_var={bm.lodo_skipped_zero_var}"
            )
            band_results[bname] = {"qualifies": False, "status": "TOO_FEW"}
            continue

        seed = BAND_SEEDS[bname]
        res = bm.besag_clifford(SWEEPS_MAIN, N_NULL_MAIN, seed)

        # Cluster-bootstrap 95% CIs on active LODO clusters
        boot_vecs = [
            (bm.e0[d], res["obs_e1"][d], res["mean_ne1"][d])
            for d in range(len(bm.clusters)) if bm.lodo_active[d]
        ]
        r2_lo, r2_hi, _ = bootstrap_ci(boot_vecs, lambda a: (1.0 - a[1] / a[0]) if a[0] > TINY else None, SEED_C1_BOOT)
        ex_lo, ex_hi, _ = bootstrap_ci(boot_vecs, lambda a: ((a[2] - a[1]) / a[0]) if a[0] > TINY else None, SEED_C1_BOOT)

        # 200-sweep sensitivity
        sens200 = bm.besag_clifford(SWEEPS_SENS, N_NULL_SENS, seed + 1000)

        # Largest-cluster drop sensitivity
        big_idx = min(range(len(bm.clusters)), key=lambda d: (-bm.sizes[d], bm.clusters[d]))
        big_cl = bm.clusters[big_idx]
        big_n = bm.sizes[big_idx]
        brows_less = [r for r in brows if r[0] != big_cl]
        bm_less = BandModel(bname, brows_less)
        if bm_less.tot_e0 > TINY and bm_less.usable_counts()[0] >= 2:
            res_less = bm_less.besag_clifford(SWEEPS_MAIN, N_NULL_MAIN, seed)
        else:
            res_less = {"r2": None, "null_r2_median": None, "r2_excess": None, "p_bc": None}

        # Pre-committed median-duration half split (same (g0+g1)+(g2+g3) associativity as BandModel.fits)
        def dur4(g: list[float]) -> float:
            return (g[0] + g[1]) + (g[2] + g[3])

        durs = sorted(dur4(r[2]) for r in brows)
        med_dur = (durs[(len(durs) - 1) // 2] + durs[len(durs) // 2]) / 2.0
        half_out = {}
        for hname, is_upper, seed_off in (("lower_half", False, 2000), ("upper_half", True, 3000)):
            hrows = [r for r in brows if (dur4(r[2]) > med_dur) == is_upper]
            if len(hrows) >= 4:
                hbm = BandModel(bname, hrows, dur_cut=(med_dur, is_upper))
                hu_cl, hu_co = hbm.usable_counts()
                if hu_cl >= 2 and hbm.tot_e0 > TINY:
                    hres = hbm.besag_clifford(SWEEPS_MAIN, N_NULL_MAIN, seed + seed_off)
                    half_out[hname] = {
                        "rows": hbm.n, "usable_clusters": hu_cl, "codas_usable": hu_co,
                        "r2": hres["r2"], "null_r2_median": hres["null_r2_median"],
                        "r2_excess": hres["r2_excess"], "r": hres["r"], "p_bc": hres["p_bc"],
                    }
                else:
                    half_out[hname] = {"rows": len(hrows), "usable_clusters": hu_cl, "codas_usable": hu_co,
                                       "r2": None, "null_r2_median": None, "r2_excess": None, "r": None, "p_bc": None}
            else:
                half_out[hname] = {"rows": len(hrows), "usable_clusters": 0, "codas_usable": 0,
                                   "r2": None, "null_r2_median": None, "r2_excess": None, "r": None, "p_bc": None}

        # Near-copy 2 ms sensitivity
        brows_nc = [(r[0], r[1], r[3]) for r in rows5_nc if r[2] == bname]
        bm_nc = BandModel(bname, brows_nc) if brows_nc else None
        if bm_nc is not None and bm_nc.usable_counts()[0] >= 2 and bm_nc.tot_e0 > TINY:
            res_nc = bm_nc.besag_clifford(SWEEPS_MAIN, N_NULL_MAIN, seed + 4000)
        else:
            res_nc = {"r2": None, "null_r2_median": None, "r2_excess": None, "p_bc": None}

        pass_5649 = (res["p_bc"] <= BAR_P and res["r2"] >= BAR_R2)
        pass_excess = (res["p_bc"] <= BAR_P and res["r2_excess"] >= BAR_R2)
        tag = "DESCRIPTIVE_CONTROL_SPENT_S01" if is_spent_control else ("HOLDS" if pass_excess else "FAIL_OR_WEAK")

        lines.append(
            f"modC1.{label}.{bname}.main rows={bm.n} usable_clusters={u_cl} codas_usable={u_co} "
            f"lodo_scored={bm.lodo_scored} lodo_skipped_zero_var={bm.lodo_skipped_zero_var} "
            f"r2={fmt_float(res['r2'])} r2_ci95={fmt_float(r2_lo)},{fmt_float(r2_hi)} "
            f"null_r2_med={fmt_float(res['null_r2_median'])} null_r2_p95={fmt_float(res['null_r2_p95'])} "
            f"r2_excess={fmt_float(res['r2_excess'])} excess_ci95={fmt_float(ex_lo)},{fmt_float(ex_hi)} "
            f"r={fmt_float(res['r'])} null_r_med={fmt_float(res['null_r_median'])} "
            f"p_bc={fmt_float(res['p_bc'])} swap_rate={fmt_float(res['swap_rate'])} "
            f"pass_5649={str(pass_5649).lower()} pass_excess={str(pass_excess).lower()} status={tag}"
        )
        lines.append(
            f"modC1.{label}.{bname}.sens200 null_r2_med={fmt_float(sens200['null_r2_median'])} "
            f"r2_excess={fmt_float(sens200['r2_excess'])} p_bc={fmt_float(sens200['p_bc'])} "
            f"swap_rate={fmt_float(sens200['swap_rate'])}"
        )
        lines.append(
            f"modC1.{label}.{bname}.drop_largest cluster={big_cl} dropped={big_n} "
            f"r2={fmt_float(res_less['r2'])} null_r2_med={fmt_float(res_less['null_r2_median'])} "
            f"r2_excess={fmt_float(res_less['r2_excess'])} p_bc={fmt_float(res_less['p_bc'])}"
        )
        lines.append(
            f"modC1.{label}.{bname}.near2ms rows={len(brows_nc)} "
            f"r2={fmt_float(res_nc['r2'])} null_r2_med={fmt_float(res_nc['null_r2_median'])} "
            f"r2_excess={fmt_float(res_nc['r2_excess'])} p_bc={fmt_float(res_nc['p_bc'])}"
        )
        for hname in ("lower_half", "upper_half"):
            ho = half_out[hname]
            lines.append(
                f"modC1.{label}.{bname}.{hname} med_dur={fmt_float(med_dur)} rows={ho['rows']} "
                f"usable_clusters={ho['usable_clusters']} r2={fmt_float(ho['r2'])} "
                f"null_r2_med={fmt_float(ho['null_r2_median'])} r2_excess={fmt_float(ho['r2_excess'])} "
                f"r={fmt_float(ho['r'])} p_bc={fmt_float(ho['p_bc'])}"
            )
        band_results[bname] = {
            "qualifies": True,
            "pass_5649": pass_5649,
            "pass_excess": pass_excess,
            "r2": res["r2"],
            "r2_excess": res["r2_excess"],
            "p_bc": res["p_bc"],
        }
    return band_results, lines


# ---------------- Module C2: Within-typeName & S01 CodaType ----------------

def eval_within_type(rows: list[tuple[str, str, list[float]]]) -> dict:
    """Evaluate pooled within-(cluster, type) r, beta, cluster-bootstrap CI, perm p, and LODO R^2."""
    cells: dict[tuple[str, str], list[tuple[float, float]]] = defaultdict(list)
    for cl, tlbl, gaps in rows:
        cells[(cl, tlbl)].append((math.log(gaps[0]), math.log(math.fsum(gaps[1:]))))

    cstats: dict[tuple[str, str], tuple[int, float, float, float, float, float]] = {}
    for key, pts in cells.items():
        k = len(pts)
        mx = math.fsum(p[0] for p in pts) / k
        my = math.fsum(p[1] for p in pts) / k
        dx = [p[0] - mx for p in pts]
        dy = [p[1] - my for p in pts]
        cstats[key] = (k, mx, my, sumprod(dx, dx), sumprod(dy, dy), sumprod(dx, dy))

    by_cl: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0, 0.0, 0])
    for (cl, _), (k, _, _, sxx, syy, sxy) in cstats.items():
        if k >= 2:
            t = by_cl[cl]
            t[0] += sxx
            t[1] += syy
            t[2] += sxy
            t[3] += k

    sorted_cls = sorted(by_cl)
    usable_cls = [cl for cl in sorted_cls if by_cl[cl][0] > TINY]
    codas_usable = sum(int(by_cl[cl][3]) for cl in usable_cls)
    tot_sxx = math.fsum(by_cl[cl][0] for cl in sorted_cls)
    tot_syy = math.fsum(by_cl[cl][1] for cl in sorted_cls)
    tot_sxy = math.fsum(by_cl[cl][2] for cl in sorted_cls)
    r_obs = corr_from_sums(tot_sxx, tot_syy, tot_sxy)
    beta_obs = (tot_sxy / tot_sxx) if tot_sxx > TINY else None

    # LODO with explicit zero-variance skip rule
    all_clusters = sorted({cl for cl, _ in cstats})
    e0_tot = 0.0
    e1_tot = 0.0
    scored = 0
    skipped = 0
    for held in all_clusters:
        train_t: dict[str, list[float]] = defaultdict(lambda: [0, 0.0, 0.0])
        tr_sxx = 0.0
        tr_sxy = 0.0
        for (cl, tlbl), (k, mx, my, cxx, _, cxy) in cstats.items():
            if cl == held:
                continue
            tt = train_t[tlbl]
            tt[0] += k
            tt[1] += k * mx
            tt[2] += k * my
            if k >= 2:
                tr_sxx += cxx
                tr_sxy += cxy
        if tr_sxx <= TINY:
            skipped += 1
            continue
        b = tr_sxy / tr_sxx
        for (cl, tlbl), (k, mx, my, cxx, cyy, cxy) in cstats.items():
            if cl != held:
                continue
            tt = train_t.get(tlbl)
            if tt is None or tt[0] < 2:
                continue
            ax = tt[1] / tt[0]
            ay = tt[2] / tt[0]
            e0_tot += cyy + k * (my - ay) ** 2
            e1_tot += cyy - 2.0 * b * cxy + b * b * cxx + k * (my - ay - b * (mx - ax)) ** 2
            scored += k
    r2 = (1.0 - e1_tot / e0_tot) if (scored > 0 and e0_tot > TINY) else None
    r_lo, r_hi, _ = bootstrap_ci(
        [(by_cl[cl][0], by_cl[cl][1], by_cl[cl][2]) for cl in sorted_cls],
        lambda a: corr_from_sums(a[0], a[1], a[2]),
        SEED_C2_BOOT,
    )
    p_perm = perm_p_within_cells(cells, r_obs, SEED_C2_PERM) if r_obs is not None else None
    return {
        "rows": len(rows),
        "usable_clusters": len(usable_cls),
        "codas_usable": codas_usable,
        "r": r_obs,
        "r_lo": r_lo,
        "r_hi": r_hi,
        "beta": beta_obs,
        "p_perm": p_perm,
        "r2_lodo": r2,
        "lodo_scored": scored,
        "lodo_skipped_zero_var": skipped,
    }


def run_module_c2_cohort(label: str, raw_rows: list[dict], cluster_fn, type_field: str,
                         include_per_type: bool) -> list[str]:
    lines: list[str] = []
    seen: set[tuple[str, int, tuple[float, ...]]] = set()
    kept: list[tuple[str, str, list[float]]] = []
    dropped_noise = 0
    for rec in raw_rows:
        cl = cluster_fn(rec)
        if cl is None or rec["interior_zero"] or rec["has_neg"]:
            continue
        n = rec["n_clicks"]
        gaps = rec["gaps"]
        if not (MIN_N <= n <= MAX_N) or any(g < MIN_GAP_S for g in gaps):
            continue
        dk = (cl, n, rec["round6"])
        if dk in seen:
            continue
        seen.add(dk)
        tlbl = (rec.get(type_field) or "").strip()
        if not is_valid_type_label(tlbl):
            dropped_noise += 1
            continue
        kept.append((cl, f"{n}:{tlbl.lower()}", gaps))

    res = eval_within_type(kept)
    lines.append(
        f"modC2.{label}.{type_field}.pooled rows={res['rows']} drop_noise={dropped_noise} "
        f"usable_clusters={res['usable_clusters']} codas_usable={res['codas_usable']} "
        f"r={fmt_float(res['r'])} r_ci95={fmt_float(res['r_lo'])},{fmt_float(res['r_hi'])} "
        f"beta={fmt_float(res['beta'])} p_perm={fmt_float(res['p_perm'])} "
        f"r2_lodo={fmt_float(res['r2_lodo'])} lodo_scored={res['lodo_scored']} "
        f"lodo_skipped_zero_var={res['lodo_skipped_zero_var']}"
    )
    if include_per_type:
        by_t: dict[str, list[tuple[str, str, list[float]]]] = defaultdict(list)
        for item in kept:
            by_t[item[1]].append(item)
        for tk in sorted(by_t):
            sub = eval_within_type(by_t[tk])
            if sub["usable_clusters"] >= MIN_CLUSTERS_C and sub["codas_usable"] >= MIN_CODAS_C:
                lines.append(
                    f"modC2.{label}.{type_field}.type.{tk} rows={sub['rows']} "
                    f"usable_clusters={sub['usable_clusters']} codas_usable={sub['codas_usable']} "
                    f"r={fmt_float(sub['r'])} r_ci95={fmt_float(sub['r_lo'])},{fmt_float(sub['r_hi'])} "
                    f"p_perm={fmt_float(sub['p_perm'])} r2_lodo={fmt_float(sub['r2_lodo'])}"
                )
    return lines


# ---------------- Module D: W01 Applicability & Power Audit ----------------

def median_six(vals: list[float]) -> float:
    s = sorted(vals)
    return (s[2] + s[3]) / 2.0


def eval_w01_row(gaps: list[float]) -> dict:
    """Apply canonical discoveries/closing.md W01 rule to one coda."""
    n_clicks = len(gaps) + 1
    out = {
        "n_clicks": n_clicks,
        "ge9_valid15": False,
        "mean_pace_le_60ms": False,
        "w01_eligible": False,
        "pace_s": None,
        "trigger_click": None,
        "trigger_elapsed_s": None,
        "within_two": None,
    }
    if n_clicks < 9:
        return out
    first8 = gaps[:8]
    if any(g < MIN_GAP_S for g in first8):
        return out
    out["ge9_valid15"] = True
    if (math.fsum(first8) / 8.0) <= 0.060 + TINY:
        out["mean_pace_le_60ms"] = True
    if first8[0] > 0.230 + TINY or first8[1] > 0.230 + TINY:
        return out
    if first8[0] >= 0.100 - TINY or first8[1] >= 0.100 - TINY:
        # Tie favors first (index 0) -> six immediately after index 0 are gaps[1:7]
        six = gaps[1:7] if first8[0] >= first8[1] else gaps[2:8]
    else:
        six = gaps[0:6]
    pace = median_six(six)
    out["pace_s"] = pace
    if not (0.030 - TINY <= pace <= 0.060 + TINY):
        return out
    out["w01_eligible"] = True
    # Starting with ICI8 (index 7, ending at click 9), first gap >= 100 ms
    for idx in range(7, len(gaps)):
        if gaps[idx] >= 0.100 - TINY:
            tclick = idx + 2  # gap index 7 ends at click 9
            out["trigger_click"] = tclick
            out["trigger_elapsed_s"] = math.fsum(gaps[: idx + 1])
            out["within_two"] = (n_clicks - tclick) <= 2
            break
    return out


def run_module_d(partitions: dict[str, list[dict]], max_ici_cols: int) -> tuple[str, list[str]]:
    lines: list[str] = []
    structural_max_clicks = max_ici_cols + 1
    total_ge12 = sum(
        1 for rows in partitions.values() for r in rows if r["n_clicks"] >= 12 and not r["interior_zero"]
    )
    lines.append(
        f"modD.schema max_ici_columns={max_ici_cols} structural_max_clicks={structural_max_clicks} "
        f"rows_ge12_clicks={total_ge12} miss_algebraically_possible={str(structural_max_clicks >= 12).lower()}"
    )

    novel_matched_forecasts = 0
    novel_matched_dates = 0
    for pname in ("NON_DOMINICA_NOVEL", "DOMINICA_NEW_OR_UNMATCHED", "DOMINICA_OVERLAP"):
        rows = partitions[pname]
        ge9 = 0
        ge9_valid15 = 0
        mean_le60 = 0
        elig_rows: list[tuple[dict, dict]] = []
        triggers = 0
        hits = 0
        misses = 0
        for rec in rows:
            if rec["interior_zero"] or rec["has_neg"]:
                continue
            if rec["n_clicks"] >= 9:
                ge9 += 1
            ev = eval_w01_row(rec["gaps"])
            if ev["ge9_valid15"]:
                ge9_valid15 += 1
            if ev["mean_pace_le_60ms"]:
                mean_le60 += 1
            if ev["w01_eligible"]:
                elig_rows.append((rec, ev))
                if ev["trigger_click"] is not None:
                    triggers += 1
                    if ev["within_two"]:
                        hits += 1
                    else:
                        misses += 1

        # Same-date peer matching (only possible when date is present)
        by_date: dict[str, list[tuple[int, dict, dict]]] = defaultdict(list)
        for idx, (rec, ev) in enumerate(elig_rows):
            if rec["date"] is not None:
                by_date[rec["date"]].append((idx, rec, ev))

        matched_fc = 0
        matched_hits = 0
        matched_exp = 0.0
        matched_dates: set[str] = set()
        for day, items in sorted(by_date.items()):
            for idx, rec, ev in items:
                tc = ev["trigger_click"]
                if tc is None:
                    continue
                te = ev["trigger_elapsed_s"]
                tp = ev["pace_s"]
                peers: list[tuple[float, int, bool]] = []
                for jdx, prec, pev in items:
                    if jdx == idx:
                        continue
                    if pev["n_clicks"] < tc:
                        continue
                    # No gap >= 100 ms from ICI8 (idx 7) through gap ending at tc (idx tc-2)
                    if any(prec["gaps"][k] >= 0.100 - TINY for k in range(7, tc - 1)):
                        continue
                    pel = math.fsum(prec["gaps"][: tc - 1])
                    if abs(pel - te) > 0.100 + TINY:
                        continue
                    if abs(pev["pace_s"] - tp) > 0.010 + TINY:
                        continue
                    dist = abs(pel - te) + 4.0 * abs(pev["pace_s"] - tp)
                    peers.append((dist, jdx, (pev["n_clicks"] - tc) <= 2))
                if peers:
                    peers.sort(key=lambda t: (t[0], t[1]))
                    top3 = peers[:3]
                    matched_fc += 1
                    matched_hits += int(bool(ev["within_two"]))
                    matched_exp += sum(int(p[2]) for p in top3) / len(top3)
                    matched_dates.add(day)

        if pname == "NON_DOMINICA_NOVEL":
            novel_matched_forecasts = matched_fc
            novel_matched_dates = len(matched_dates)

        lines.append(
            f"modD.{pname} rows={len(rows)} ge9={ge9} ge9_valid15={ge9_valid15} "
            f"mean_pace_le60ms={mean_le60} w01_eligible={len(elig_rows)} triggers={triggers} "
            f"hits={hits} misses={misses} matched_forecasts={matched_fc} "
            f"matched_hits={matched_hits} matched_peer_exp={fmt_float(matched_exp)} "
            f"matched_dates={len(matched_dates)}"
        )

    if structural_max_clicks <= 10 or total_ge12 == 0:
        verdict_d = "STRUCTURALLY_INELIGIBLE_10_CLICK_CAP"
    elif novel_matched_forecasts < 20 or novel_matched_dates < 4:
        verdict_d = "UNDERPOWERED"
    else:
        verdict_d = "EVALUABLE"
    lines.append(f"modD.verdict {verdict_d}")
    return verdict_d, lines


# ---------------- Full Pipeline ----------------

def run_pipeline(data_dir: Path) -> bytes:
    loaded = load_manifest_and_verify(data_dir)
    gero, anomalies = parse_gero2016(loaded["GERO2016"][1])
    s01_dc = parse_s01_dc(loaded["S01_DC"][1])
    s01_dlg = parse_s01_dlg(loaded["S01_DLG"][1])
    s28v_full, s28v_l25 = parse_s28v(loaded["S28V"][1])

    lines: list[str] = [
        f"meta.plan_sha256 {PLAN_SHA256}",
        f"meta.manifest_sha256 {MANIFEST_SHA256}",
        f"meta.gero2016_sha256 {loaded['GERO2016'][0]['sha256']}",
        f"meta.s01_dc_sha256 {loaded['S01_DC'][0]['sha256']}",
        f"meta.s01_dlg_sha256 {loaded['S01_DLG'][0]['sha256']}",
        f"meta.s28v_sha256 {loaded['S28V'][0]['sha256']}",
    ]

    mod_a, lines_a = run_module_a(gero, anomalies, s01_dc, s01_dlg, s28v_full, s28v_l25)
    lines.extend(lines_a)

    dom_ov = mod_a["dom_overlap"]
    dom_unm = mod_a["dom_unmatched"]
    non_dom = mod_a["non_dom_novel"]

    # Module B
    b_novel, lb1 = run_module_b_cohort("NON_DOMINICA_NOVEL", non_dom, lambda r: r["date"] or f"U{r['unit']}", False)
    _, lb2 = run_module_b_cohort("DOMINICA_NEW_OR_UNMATCHED", dom_unm, lambda r: r["date"] or f"U{r['unit']}", False)
    _, lb3 = run_module_b_cohort("DOMINICA_OVERLAP_ALL", dom_ov, lambda r: r["date"], True)
    _, lb4 = run_module_b_cohort("DOMINICA_OVERLAP_EC1", [r for r in dom_ov if r["clan"] == "EC1"], lambda r: r["date"], True)
    _, lb5 = run_module_b_cohort("DOMINICA_OVERLAP_EC2", [r for r in dom_ov if r["clan"] == "EC2"], lambda r: r["date"], True)
    _, lb6 = run_module_b_cohort("DOMINICA_OVERLAP_NATIVE_UNIT", dom_ov, lambda r: f"U{r['unit']}", True)
    for blk in (lb1, lb2, lb3, lb4, lb5, lb6):
        lines.extend(blk)

    # Module C1 (#5649 5-click rhythm bands + Besag-Clifford)
    c1_novel, lc1 = run_module_c1_cohort("NON_DOMINICA_NOVEL", non_dom, lambda r: r["date"] or f"U{r['unit']}", False)
    _, lc2 = run_module_c1_cohort("DOMINICA_OVERLAP_ALL", dom_ov, lambda r: r["date"], True)
    _, lc3 = run_module_c1_cohort("DOMINICA_OVERLAP_EC1", [r for r in dom_ov if r["clan"] == "EC1"], lambda r: r["date"], True)
    _, lc4 = run_module_c1_cohort("DOMINICA_OVERLAP_EC2", [r for r in dom_ov if r["clan"] == "EC2"], lambda r: r["date"], True)
    for blk in (lc1, lc2, lc3, lc4):
        lines.extend(blk)

    # Module C2 (within-typeName + S01 CodaType drift sensitivity)
    lines.extend(run_module_c2_cohort("NON_DOMINICA_NOVEL", non_dom, lambda r: r["date"] or f"U{r['unit']}", "type_label", True))
    lines.extend(run_module_c2_cohort("DOMINICA_OVERLAP_ALL", dom_ov, lambda r: r["date"], "type_label", True))
    lines.extend(run_module_c2_cohort("DOMINICA_OVERLAP_ALL", dom_ov, lambda r: r["date"], "s01_coda_type", False))
    lines.extend(run_module_c2_cohort("DOMINICA_OVERLAP_EC1", [r for r in dom_ov if r["clan"] == "EC1"], lambda r: r["date"], "type_label", False))
    lines.extend(run_module_c2_cohort("DOMINICA_OVERLAP_EC1", [r for r in dom_ov if r["clan"] == "EC1"], lambda r: r["date"], "s01_coda_type", False))
    lines.extend(run_module_c2_cohort("DOMINICA_OVERLAP_EC2", [r for r in dom_ov if r["clan"] == "EC2"], lambda r: r["date"], "type_label", False))
    lines.extend(run_module_c2_cohort("DOMINICA_OVERLAP_EC2", [r for r in dom_ov if r["clan"] == "EC2"], lambda r: r["date"], "s01_coda_type", False))

    # Module D (W01)
    verdict_d, lines_d = run_module_d(
        {
            "NON_DOMINICA_NOVEL": non_dom,
            "DOMINICA_NEW_OR_UNMATCHED": dom_unm,
            "DOMINICA_OVERLAP": dom_ov,
        },
        anomalies["max_ici_columns"],
    )
    lines.extend(lines_d)

    # Overall pre-committed clean transfer verdict (Section 7 of plan.md)
    if len(non_dom) == 0:
        transfer_verdict = "NO_NOVEL_TRANSFER_SAMPLE"
    else:
        c1_any_qual = any(v.get("qualifies") for v in c1_novel.values())
        c1_any_pass = any(v.get("qualifies") and v.get("pass_5649") and v.get("pass_excess") for v in c1_novel.values())
        if not b_novel["qualifies"] and not c1_any_qual:
            transfer_verdict = "UNDERPOWERED_NOVEL_SAMPLE"
        elif b_novel["bar_status"] == "PASS" and c1_any_pass:
            transfer_verdict = "CLEAN_TRANSFER_PASS"
        else:
            transfer_verdict = "CLEAN_TRANSFER_MIXED_OR_FAIL"

    lines.append(f"overall.modA_verdict {mod_a['verdict_a']}")
    lines.append(f"overall.clean_transfer_verdict {transfer_verdict}")
    lines.append(f"overall.modD_w01_verdict {verdict_d}")

    payload = ("\n".join(lines) + "\n").encode("utf-8")
    # Final output hygiene guard (no CR, no nan/inf)
    txt = payload.decode("utf-8")
    require("\r" not in txt, "CR in summary output")
    for bad in ("nan", "inf"):
        for ln in lines:
            for tok in ln.split():
                val = tok.split("=", 1)[-1].lower()
                for sub in val.split(","):
                    if sub in {bad, "+" + bad, "-" + bad}:
                        raise ValueError(f"Non-finite or forbidden token in summary line: {ln}")
    return payload


# ---------------- Self-Tests (no assert, works under python3 -O) ----------------

def build_tiny_xlsx_bytes() -> bytes:
    """Create a minimal valid OOXML workbook with sharedStrings and sparse cells."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(
            "xl/workbook.xml",
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            '<sheets><sheet name="ICI data" sheetId="1" r:id="rId1"/></sheets></workbook>',
        )
        zf.writestr(
            "xl/_rels/workbook.xml.rels",
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" '
            'Target="worksheets/sheet1.xml"/></Relationships>',
        )
        zf.writestr(
            "xl/sharedStrings.xml",
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            '<si><t>codaNUM</t></si><si><t>5   1+1+3</t></si><si><t>Unit</t></si></sst>',
        )
        zf.writestr(
            "xl/worksheets/sheet1.xml",
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>'
            '<row r="1"><c r="A1" t="s"><v>0</v></c><c r="B1" t="inlineStr"><is><t>ICI1</t></is></c>'
            '<c r="L1" t="s"><v>2</v></c></row>'
            '<row r="2"><c r="A2"><v>7</v></c><c r="B2"><v>0.25</v></c>'
            '<c r="K2" t="s"><v>1</v></c><c r="L2"><v>3</v></c></row>'
            '</sheetData></worksheet>',
        )
    return buf.getvalue()


def self_test() -> None:
    # 1. XLSX round-trip
    rows_x = read_xlsx_sheet_bytes(build_tiny_xlsx_bytes(), "ICI data")
    require(len(rows_x) == 2 and rows_x[0][0] == "codaNUM" and rows_x[0][1] == "ICI1" and rows_x[0][11] == "Unit",
            f"XLSX header parse failed: {rows_x}")
    require(rows_x[1][0] == "7" and rows_x[1][1] == "0.25" and rows_x[1][10] == "5   1+1+3" and rows_x[1][11] == "3",
            f"XLSX sparse row parse failed: {rows_x}")

    # 2. Symmetrical non-finite rejection + NA preservation
    for tok in ("nan", "NaN", "inf", "-inf", "+Infinity"):
        raised = False
        try:
            parse_finite_float(tok)
        except ValueError:
            raised = True
        require(raised, f"Failed to reject non-finite input {tok!r}")
    for bad_v in (float("nan"), float("inf"), float("-inf")):
        raised = False
        try:
            fmt_float(bad_v)
        except ValueError:
            raised = True
        require(raised, f"Failed to reject non-finite output {bad_v!r}")
    require(fmt_float(None) == "NA", "NA preservation failed")
    require(abs(sumprod([1.5, -2.0, 4.0], [2.0, 3.0, 0.5]) - (-1.0)) < 1e-12, "sumprod check failed")

    # 3. Module B zero-variance LODO skip rule + positive vs null synthetic test
    # Construct 3 clusters: cluster A has varying x, clusters B and C have identical constant x!
    # When A is held out, training clusters B+C have tr_sxx == 0 -> A MUST be skipped!
    zv_rows = [
        ("A", 5, [0.10, 0.15, 0.15, 0.15], "5r1"),
        ("A", 5, [0.30, 0.45, 0.45, 0.45], "5r1"),
        ("B", 5, [0.20, 0.20, 0.20, 0.20], "5r1"),
        ("B", 5, [0.20, 0.25, 0.25, 0.25], "5r1"),
        ("C", 5, [0.20, 0.30, 0.30, 0.30], "5r1"),
        ("C", 5, [0.20, 0.35, 0.35, 0.35], "5r1"),
    ]
    zv_res = eval_t5076_core(zv_rows)
    require(zv_res["lodo_skipped_zero_var"] == 1 and zv_res["lodo_scored"] == 4,
            f"Zero-variance LODO skip rule failed: {zv_res}")

    # Synthetic 10-cluster positive vs null T-5076
    rng = random.Random(42)
    pos_rows = []
    null_rows = []
    for c in range(10):
        cl = f"2020-01-{c + 1:02d}"
        for _ in range(36):
            n = rng.choice((4, 5, 5, 6))
            tempo = rng.gauss(0.0, 0.25)
            gp = [0.2 * math.exp(tempo + rng.gauss(0.0, 0.06)) for _ in range(n - 1)]
            gn = [0.2 * math.exp(rng.gauss(0.0, 0.25)) for _ in range(n - 1)]
            pos_rows.append((cl, n, gp, "5r1"))
            null_rows.append((cl, n, gn, "5r1"))
    pr = eval_t5076_core(pos_rows)
    nr = eval_t5076_core(null_rows)
    require(pr["bar_status"] == "PASS" and pr["r"] > 0.7 and pr["r2_lodo"] > 0.4, f"Synthetic PASS failed: {pr}")
    require(nr["bar_status"] == "FAIL", f"Synthetic FAIL failed: {nr}")

    # 4. Module C1 Besag-Clifford band invariance + signal detection
    bc_rows = []
    cid = 1
    for c in range(10):
        cl = f"2020-02-{c + 1:02d}"
        have = 0
        while have < 18:
            tempo = rng.gauss(0.0, 0.22)
            g = [0.2 * math.exp(tempo + rng.gauss(0.0, 0.05)),
                 0.2 * math.exp(tempo + rng.gauss(0.0, 0.05)),
                 0.1055 * math.exp(tempo + rng.gauss(0.0, 0.05)),
                 0.1055 * math.exp(tempo + rng.gauss(0.0, 0.05))]
            if band_of_gaps(g) == "right":
                bc_rows.append((cl, cid, g))
                cid += 1
                have += 1
    bm = BandModel("right", bc_rows)
    st = list(range(bm.n))
    bm.run_sweeps(st, 20, random.Random(99))
    require(sorted(st) == list(range(bm.n)), "Besag-Clifford broke permutation bijection")
    for i in range(bm.n):
        require(bm.fits(i, st[i]), f"Besag-Clifford left band at {i}")
    bc_res = bm.besag_clifford(20, 99, 1234)
    require(bc_res["p_bc"] <= 0.05 and bc_res["r2_excess"] > 0.10, f"Besag-Clifford signal check failed: {bc_res}")
    # Odd-count exact median boundary check (lower_half <= med, upper_half > med)
    odd_rows = bc_rows[:-1] if len(bc_rows) % 2 == 0 else bc_rows
    odurs = sorted((r[2][0] + r[2][1]) + (r[2][2] + r[2][3]) for r in odd_rows)
    omed = odurs[len(odurs) // 2]
    lo_half = [r for r in odd_rows if ((r[2][0] + r[2][1]) + (r[2][2] + r[2][3])) <= omed]
    hi_half = [r for r in odd_rows if ((r[2][0] + r[2][1]) + (r[2][2] + r[2][3])) > omed]
    require(len(lo_half) + len(hi_half) == len(odd_rows), "Odd median split lost rows")
    _ = BandModel("right", lo_half, dur_cut=(omed, False))
    _ = BandModel("right", hi_half, dur_cut=(omed, True))

    # 5. Module D W01 opening screen, 10-click cap, and 14-click miss test
    # 10-click rapid coda triggering at click 9 (ICI8 = 0.120 s) -> hit (1 click remaining)
    ev10 = eval_w01_row([0.042, 0.044, 0.041, 0.046, 0.045, 0.050, 0.055, 0.120, 0.050])
    require(ev10["w01_eligible"] and ev10["trigger_click"] == 9 and ev10["within_two"] is True,
            f"W01 10-click check failed: {ev10}")
    # 14-click rapid coda triggering at click 9 (5 clicks remaining) -> miss
    ev14 = eval_w01_row([0.042, 0.044, 0.041, 0.046, 0.045, 0.050, 0.055, 0.120, 0.050, 0.050, 0.050, 0.050, 0.050])
    require(ev14["w01_eligible"] and ev14["trigger_click"] == 9 and ev14["within_two"] is False,
            f"W01 14-click miss check failed: {ev14}")
    # Opening shift rule when ICI1 >= 100 ms (tie favors ICI1 -> gaps[1:7])
    ev_shift = eval_w01_row([0.150, 0.150, 0.040, 0.040, 0.040, 0.040, 0.040, 0.120, 0.040])
    require(ev_shift["w01_eligible"] and abs(ev_shift["pace_s"] - 0.040) < 1e-12, f"W01 shift rule failed: {ev_shift}")
    # Verify fail-closed digest check on tampered temp file
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "x.bin"
        tp.write_bytes(b"hello")
        bad_hash = False
        try:
            verify_file_digest(tp, "0" * 64, label="tmp")
        except ValueError:
            bad_hash = True
        require(bad_hash, "SHA-256 mismatch did not raise")

    print("analyze.py self-test PASS (all synthetic checks verified under -O)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", type=Path, default=None, help="External cache directory (or set WHALES_DATA_DIR)")
    ap.add_argument("--no-write", action="store_true", help="Replay and verify summary.txt without writing")
    ap.add_argument("--self-test", action="store_true", help="Run offline synthetic self-tests")
    args = ap.parse_args()

    if args.self_test:
        self_test()
        return 0

    data_dir = args.data_dir or (Path(os.environ["WHALES_DATA_DIR"]) if os.environ.get("WHALES_DATA_DIR") else None)
    if data_dir is None:
        sys.exit("Set WHALES_DATA_DIR or pass --data-dir pointing to the external data cache")

    payload = run_pipeline(data_dir)
    target = HERE / "summary.txt"
    if args.no_write:
        if not target.is_file():
            sys.exit("Missing summary.txt for --no-write replay")
        if target.read_bytes() != payload:
            sys.exit("Replay FAIL: summary.txt differs from recomputed output")
        print(f"Replay PASS: 0 byte differences across {len(payload.splitlines())} lines")
        return 0

    target.write_bytes(payload)
    print(f"Wrote {target.name}: {len(payload.splitlines())} lines, {len(payload)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
