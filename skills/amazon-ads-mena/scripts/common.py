"""Shared helpers: load Amazon report (CSV or XLSX) and find columns by fuzzy name."""
import csv
import sys
from pathlib import Path


def load_rows(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        try:
            import openpyxl
        except ImportError:
            sys.exit("Install openpyxl to read .xlsx: pip install openpyxl")
        ws = openpyxl.load_workbook(p, read_only=True, data_only=True).active
        rows = list(ws.iter_rows(values_only=True))
        header = [str(h or "").strip() for h in rows[0]]
        return [dict(zip(header, r)) for r in rows[1:] if any(v is not None for v in r)]
    with open(p, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def col(rows, *candidates):
    """Return the first header that contains any candidate (case-insensitive)."""
    headers = list(rows[0].keys()) if rows else []
    for cand in candidates:
        for h in headers:
            if cand.lower() in h.lower():
                return h
    raise KeyError(f"None of {candidates} found in columns: {headers}")


def num(v):
    if v is None or v == "":
        return 0.0
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).replace(",", "").replace("%", "").strip()
    for sym in ("EGP", "SAR", "AED", "$", "ج.م"):
        s = s.replace(sym, "")
    try:
        return float(s)
    except ValueError:
        return 0.0
