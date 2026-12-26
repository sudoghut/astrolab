"""S3 of amendment 5 (README 2.6, 3.1, 4.7): the aberration loop from Bradley's zenith-sector readings.

Data: Busch 1838, *Reduction of the observations made by Bradley at Kew and Wansted*, Table V. Only two
columns are used as data: "Day of Observation" and "Observation, Division of Microm." (with "Seconds" =
division x scale, Busch's own conversion, kept as a checksum of the transcription). Busch's precession,
nutation, aberration, "Sum" and "Reduced to 1730" columns are his model; they are never used in the fit. The
"Sum" column is read only to check the transcribed dates (a date error shows as a jump in a smooth column).

Transcription (amendment 5d, README 4.7): two scans of two physical copies on the Internet Archive, each with
its own OCR and word positions (UC Libraries, `reductionofobser00buscrich`; Oxford, `reductionobserv00buscgoog`),
the distantreader text of the HathiTrust scan as a third vote on (division, seconds), Busch's printed
corrections (p. 56) and a table of rows checked by eye on the page images (`S3_IMAGE_CHECKS`).
"""
import datetime as dt
import difflib
import math
import re
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

import numpy as np

# ---------------------------------------------------------------- sources
IA_COPIES = {"uc": "reductionofobser00buscrich", "ox": "reductionobserv00buscgoog"}


def ia_url(ident):
    return f"https://archive.org/download/{ident}/{ident}_djvu.xml"


DISTANTREADER_URL = "https://distantreader.org/stacks/trust/uc2/uc2_ark+=13960=t7dr2r44m.txt"
DJVU_MAX_BYTES = 12_000_000
TEXT_MAX_BYTES = 1_000_000
UC_PAGE_OFFSET = 33          # printed page = scan index - 33 in the UC copy (its page_numbers.json)

SCALE_W = 0.98886            # Wanstead: 1 division = 0.98886", Bradley's calibration (README 3.1)
SCALE_K = 0.992226           # Kew: 1 division = 0.992226", from screw pitch and focal length (Busch p. 2)
PAIR_TOL = 0.025             # arcsec: |division x scale - seconds| as printed (Busch's rounding is sometimes 0.02 off;
                             # an OCR slip of one digit in the division is at least 0.1 division = 0.099")

# Busch p. 6 (scan index 13, read on the page image): right ascension and declination for 1730, in Table I's
# order, which is also Table V's order. The column is headed "Annual Precession for 1730" but holds the right
# ascensions in degrees (4 deg to 358 deg, increasing); only R.A. to 0.1 deg is used (README 3.1).
#            name           R.A. 1730 (d, m, s)   Dec 1730 (d, m, s)
# In the order of the Table V tables (p. 6 lists gamma Per before alpha Per; Table V has alpha Per, P = 41 5', first:
# the heading declinations and the p. 6 declinations agree star by star only in this order; tested).
STARS_P6 = [
    ("lambda Cas", (4, 15, 55.5), (53, 1, 36.09)),
    ("alpha Cas", (6, 20, 53.5), (55, 3, 6.88)),
    ("tau Per", (38, 49, 57.4), (51, 37, 56.46)),
    ("alpha Per", (46, 18, 21.4), (48, 52, 15.84)),
    ("gamma Per", (41, 21, 48.6), (52, 25, 17.12)),
    ("delta Per", (50, 57, 49.3), (46, 53, 34.03)),
    ("9 Aur", (71, 24, 23.0), (51, 11, 51.66)),
    ("alpha Aur", (74, 12, 5.2), (45, 41, 0.71)),
    ("18 Cam", (77, 22, 41.0), (56, 58, 59.19)),
    ("delta Aur", (84, 19, 51.2), (54, 12, 58.30)),
    ("35 Cam", (85, 46, 16.1), (51, 32, 10.54)),
    ("46 Aur", (91, 1, 18.5), (49, 23, 4.52)),
    ("beta UMa", (161, 19, 48.6), (57, 49, 25.75)),
    ("psi UMa", (163, 35, 14.1), (45, 57, 28.21)),
    ("gamma UMa", (174, 52, 5.4), (55, 11, 44.26)),
    ("epsilon UMa", (190, 30, 49.4), (57, 25, 56.99)),
    ("zeta UMa", (198, 14, 53.5), (56, 20, 37.59)),
    ("eta UMa", (204, 12, 52.4), (50, 40, 16.33)),
    ("beta Dra", (261, 5, 16.6), (52, 30, 50.45)),
    ("iota Her", (262, 57, 28.2), (46, 9, 54.81)),
    ("xi Dra", (267, 13, 10.5), (56, 55, 29.12)),
    ("gamma Dra", (267, 35, 11.1), (51, 32, 2.48)),
    ("beta Cas", (358, 44, 56.9), (57, 39, 36.87)),
]

# Table V headings "Assuming P = d m + s", read on the page images; 18 Cam and epsilon UMa as corrected on p. 56.
# P is the polar distance Busch assumed; its declination 90 deg - P is used for the zenith distance (README 3.1).
HEAD_P = [
    (36, 55, 99), (34, 55, 13), (38, 20, 28), (41, 5, 71), (37, 35, -114), (43, 5, 7), (38, 45, 93), (44, 15, 148),
    (33, 0, -43), (35, 45, 13), (38, 25, 72), (40, 35, 24), (32, 15, -360), (44, 0, 65), (34, 45, 95), (32, 30, 143),
    (33, 35, 160), (39, 15, 189), (37, 30, -147), (43, 50, -90), (33, 0, 133), (38, 25, 82), (32, 20, -81),
    (38, 28, -4),   # Kew, gamma Dra
]
KEW_STAR = 23       # the 24th table, "Reduction of the Observations at Kew", gamma Draconis

# Busch's corrections, "communicated by Dr. Busch after the Tables were printed" (p. 56, read on the image).
# Only those that touch the columns used here: (printed page, date as printed, field, printed, corrected).
ERRATA = [
    (19, "1740-02-02", "sec", "71.58", "71.50"),
    (19, "1728-07-09", "div", "88.9", "88.0"),
    (32, "1728-12-27", "div", "145.0", "145.5"),
    (49, "1729-01-01", "sec", "91.16", "91.96"),
    (51, "1734-07-16", "sec", "71.64", "71.69"),
    (51, "1736-08-11", "date", "1736-08-11", "1736-09-11"),
    (51, "1737-09-23", "date", "1737-09-23", "1737-12-23"),
]
# Corrections of the other columns (Busch's model: precession, nutation, aberration, sum, reduced) and of
# Table I are not needed. 18 Cam and epsilon UMa P headings are in HEAD_P.

# ---------------------------------------------------------------- OCR parsing

MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
_TR = str.maketrans({"L": "1", "l": "1", "I": "1", "O": "0", "o": "0", "J": "1", ",": ".", "S": "5", "B": "8",
                     "Q": "0", "D": "0", "i": "1", "!": "1", "|": "1", "^": ".", "?": ".", "*": ".", ":": ".",
                     "\u00b7": "."})


def _clean(t):
    return re.sub(r"[\"'\u2019\u201d\u00b0]", "", t or "").strip()


def month_of(t):
    t = _clean(t).lower().strip(".,;:")
    if len(t) < 3 or not t[0].isalpha():
        return None
    for k, m in enumerate(MONTHS):
        if t[:3] == m:
            return k + 1
    alias = {"jane": 6, "scpt": 9, "sejt": 9, "0ct": 10, "n0v": 11, "dcc": 12, "jau": 1, "ang": 8, "mav": 5, "fcb": 2}
    return alias.get(t[:4], alias.get(t[:3]))


def year_of(t):
    s = _clean(t).replace("/", "7").replace("l", "1").replace("I", "1")
    return int(s) if re.fullmatch(r"17[234]\d", s) else None


def day_of(t):
    s = _clean(t).replace("l", "1").replace("I", "1").replace("O", "0").replace("o", "0")
    m = re.fullmatch(r"(\d{1,2})[,.](\d{1,2})", s)
    if m and 1 <= int(m.group(1)) < int(m.group(2)) <= 31 and int(m.group(2)) - int(m.group(1)) <= 3:
        return (int(m.group(1)) + int(m.group(2))) / 2      # an observation dated over two nights, "17,18"
    return int(s) if re.fullmatch(r"\d{1,2}", s) and 1 <= int(s) <= 31 else None


def num_variants(t):
    """Readings of one OCR token as a decimal number (several when the OCR is ambiguous)."""
    s = _clean(t).translate(_TR)
    out = set()
    for s2 in {s, s.replace("/", "7"), s.replace("/", "1"), s.replace("-", "."), s.replace("-", "") if "." in s else s}:
        m = re.fullmatch(r"(\d+)[.\-](\d+)", s2)
        if m:
            out.add(m.group(1) + "." + m.group(2))
        if re.fullmatch(r"\d+", s2):
            for k in (1, 2):
                if len(s2) > k:
                    out.add(s2[:-k] + "." + s2[-k:])
    return out


def djvu_pages(path):
    root = ET.parse(path).getroot()
    out = []
    for k, obj in enumerate(root.iter("OBJECT")):
        words = []
        for w in obj.iter("WORD"):
            x0, y1, x1, y0 = map(int, w.get("coords").split(",")[:4])
            words.append({"t": w.text or "", "x0": x0, "x1": x1, "y0": y0, "y1": y1})
        out.append({"i": k, "w": int(obj.get("width")), "h": int(obj.get("height")), "words": words})
    return out


def _rows(page, gap):
    ws = sorted(page["words"], key=lambda w: (w["y0"] + w["y1"]) / 2)
    rows, cur = [], []
    for w in ws:
        yc = (w["y0"] + w["y1"]) / 2
        if cur and yc - cur[-1][0] > gap:
            rows.append(cur)
            cur = []
        cur.append((yc, w))
    if cur:
        rows.append(cur)
    return [(int(r[0][0]), sorted([w for _, w in r], key=lambda w: w["x0"])) for r in rows]


def _signed(text):
    """Signed two-decimal numbers of a row, in order (Busch's columns after the division)."""
    vals, sign = [], None
    for t in text.split():
        c = _clean(t)
        if c == "+":
            sign = "+"
            continue
        if c in ("-", "\u2014", "\u2013", "_", "-\u2014"):
            sign = "-"
            continue
        m = re.fullmatch(r"([+\-\u2014]?)(.*)", c)
        v = [x for x in num_variants(m.group(2)) if len(x.split(".")[1]) == 2]
        if len(v) == 1:
            x = float(v[0])
            if (m.group(1) or sign) in ("-", "\u2014"):
                x = -x
            vals.append(x)
        sign = None
    return vals


def extract(pages):
    """All data rows of Table V in one copy, in reading order, with the star index from the headings."""
    out = []
    first = next(p["i"] for p in pages if "Wanstead" in " ".join(w["t"] for w in p["words"])
                 and "Reduction" in " ".join(w["t"] for w in p["words"]))
    site, star, done = "W", -1, False
    for p in pages[first:]:
        if done:
            break
        gap = 15 * p["h"] / 3302
        for y, r in _rows(p, gap):
            txt = " ".join(w["t"] for w in r)
            if "CORRECTIONS" in txt:
                done = True
                break
            if "Kew" in txt and "Reduction" in txt:
                site = "K"
            if re.search(r"Assum|Aseum|Awum|Assnm", txt):
                star += 1
                out.append({"head": True, "page": p["i"], "y": y, "star": star, "site": site})
                continue
            toks = [w for w in r if _clean(w["t"]) not in ("", "+", "-", "\u2014", "\u2013", "_", "-\u2014")]
            if len(toks) < 3 or star < 0:
                continue
            yr = mo = dy = None
            k = 0
            while k < len(toks) and k < 3:
                t = toks[k]["t"]
                if yr is None and mo is None and dy is None and year_of(t):
                    yr = year_of(t)
                    k += 1
                    continue
                if mo is None and dy is None and month_of(t):
                    mo = month_of(t)
                    k += 1
                    continue
                if dy is None and day_of(t) is not None:
                    dy = day_of(t)
                    k += 1
                break
            if dy is None:
                continue
            rest = toks[k:k + 4]
            scale = SCALE_W if site == "W" else SCALE_K
            dv = num_variants(rest[0]["t"]) if rest else set()
            sc = num_variants(rest[1]["t"]) if len(rest) > 1 else set()
            if len(rest) > 2 and re.fullmatch(r"\d+", _clean(rest[1]["t"])) and re.fullmatch(r"\d\d", _clean(rest[2]["t"])):
                sc |= {_clean(rest[1]["t"]) + "." + _clean(rest[2]["t"])}
            cands = sorted({(a, b) for a in dv for b in sc if abs(float(a) * scale - float(b)) <= PAIR_TOL})
            out.append({"page": p["i"], "y": y, "site": site, "star": star, "yr": yr, "mo": mo, "dy": dy,
                        "cands": cands, "div_raw": rest[0]["t"] if rest else None,
                        "sec_raw": rest[1]["t"] if len(rest) > 1 else None, "signed": _signed(txt), "text": txt})
    return out


def _key(r):
    return (r["dy"], r["cands"][0][0] if r["cands"] else _clean(r["div_raw"] or "?"))


def merge(A, B):
    """Align the UC rows (A) with the Oxford rows (B). Rows found in only one copy are kept and marked; an
    Oxford-only row is placed at the UC position interpolated from its matched neighbours, and takes the star
    of the UC heading above it."""
    heads = [r for r in A if r.get("head")]
    A = [r for r in A if not r.get("head")]
    B = [r for r in B if not r.get("head")]
    sm = difflib.SequenceMatcher(None, [_key(r) for r in A], [_key(r) for r in B], autojunk=False)
    out = []

    def close(a, b):
        ka, kb = _key(a), _key(b)
        return ka[0] == kb[0] or ka[1] == kb[1]

    for op, a0, a1, b0, b1 in sm.get_opcodes():
        if op == "equal":
            out += [{**A[i], "ox": B[j], "src": "both"} for i, j in zip(range(a0, a1), range(b0, b1))]
            continue
        j = b0
        for i in range(a0, a1):
            k = next((jj for jj in range(j, b1) if close(A[i], B[jj])), None)
            if k is None:
                out.append({**A[i], "ox": None, "src": "uc"})
                continue
            out += [{**B[jj], "ox": B[jj], "src": "ox", "page": None} for jj in range(j, k)]
            out.append({**A[i], "ox": B[k], "src": "both"})
            j = k + 1
        out += [{**B[jj], "ox": B[jj], "src": "ox", "page": None} for jj in range(j, b1)]
    # place the Oxford-only rows
    both = [k for k, r in enumerate(out) if r["src"] == "both"]
    for k, r in enumerate(out):
        if r["src"] != "ox":
            continue
        p = max((q for q in both if q < k), default=None)
        n = min((q for q in both if q > k), default=None)
        P, N = (out[p] if p is not None else None), (out[n] if n is not None else None)
        oy, opg = r["ox"]["y"], r["ox"]["page"]
        if P and N and P["page"] == N["page"] and P["ox"]["page"] == opg == N["ox"]["page"] and N["ox"]["y"] != P["ox"]["y"]:
            r["page"] = P["page"]
            r["y"] = P["y"] + (oy - P["ox"]["y"]) * (N["y"] - P["y"]) / (N["ox"]["y"] - P["ox"]["y"])
        elif P and P["ox"]["page"] == opg:
            r["page"], r["y"] = P["page"], P["y"] + (oy - P["ox"]["y"]) * 2.0
        elif N and N["ox"]["page"] == opg:
            r["page"], r["y"] = N["page"], N["y"] - (N["ox"]["y"] - oy) * 2.0
        else:
            r["page"], r["y"] = (P["page"], P["y"] + 0.5) if P else (N["page"], N["y"] - 0.5)
    out.sort(key=lambda r: (r["page"], r["y"]))
    for r in out:
        h = [hh for hh in heads if (hh["page"], hh["y"]) < (r["page"], r["y"])]
        if h:
            r["star"], r["site"] = h[-1]["star"], h[-1]["site"]
    # an Oxford-only row is used only if its (division, seconds) pass the check
    return [r for r in out if r["src"] != "ox" or r["cands"]]


def dr_pairs(text):
    """Consecutive (division, seconds) pairs in the distantreader text that pass the scale check."""
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    W, K = Counter(), Counter()
    for a, b in zip(lines, lines[1:]):
        for x in num_variants(a):
            for y in num_variants(b):
                if abs(float(x) * SCALE_W - float(y)) <= PAIR_TOL:
                    W[(x, y)] += 1
                if abs(float(x) * SCALE_K - float(y)) <= PAIR_TOL:
                    K[(x, y)] += 1
    return W, K


# Rows checked by eye on the UC page images (scan index, as in the image URL), applied after the dates are
# carried forward and Busch's corrections applied. ("div", star, date, division) sets a division the OCR
# could not read; ("misprint", star, date) leaves out a row printed with a division and seconds that disagree;
# ("ok", star, date) records that a flagged row was checked and is as printed. Every entry must match exactly
# one row (test).
S3_IMAGE_CHECKS = [
    # OCR could not read the seconds; division read on the image
    ("div", 10, "1728-02-04", "58.0"),
    # printed with a division and seconds that disagree, and not in Busch's corrections: left out (README 4.7 S3 step 9)
    ("misprint", 1, "1728-04-29"), ("misprint", 4, "1729-12-14"), ("misprint", 7, "1728-04-01"),
    ("misprint", 9, "1728-09-29"), ("misprint", 17, "1728-04-27"), ("misprint", 17, "1738-06-29"),
    ("misprint", 19, "1728-03-29"), ("misprint", 21, "1728-02-21"), ("misprint", 21, "1730-10-01"),
    ("misprint", 21, "1735-09-20"), ("misprint", 22, "1728-12-15"), ("misprint", 22, "1730-12-22"),
    ("misprint", 23, "1727-03-02"),
    # flagged and found as printed (Oxford-only rows the UC OCR missed; Busch's Sum check; one source only)
    ("ok", 15, "1728-05-22"), ("ok", 6, "1728-11-27"), ("ok", 6, "1740-01-31"), ("ok", 15, "1729-02-07"),
    ("ok", 15, "1729-07-15"), ("ok", 16, "1730-09-29"), ("ok", 16, "1736-09-19"), ("ok", 17, "1729-07-06"),
    ("ok", 17, "1729-10-18"), ("ok", 17, "1739-05-07"), ("ok", 21, "1747-09-13"), ("ok", 23, "1726-06-03"),
    ("ok", 15, "1728-10-22"),
]


def _iso(y, m, d):
    base = dt.date(y, m, int(d))
    return base.isoformat() + (".5" if d != int(d) else "")


def build(uc_pages, ox_pages, dr_text, checks=None):
    """The transcribed table: one row per observation with star, site, date, division, seconds and provenance."""
    checks = S3_IMAGE_CHECKS if checks is None else checks
    A, B = extract(uc_pages), extract(ox_pages)
    rows = merge(A, B)
    W, K = dr_pairs(dr_text)
    # (division, seconds): votes of the UC OCR, the Oxford OCR and the distantreader text
    for r in rows:
        votes = Counter()
        pa = tuple(r["cands"][0]) if r["src"] != "ox" and r["cands"] else None
        pb = tuple(r["ox"]["cands"][0]) if r["ox"] and r["ox"]["cands"] else None
        for p in (pa, pb):
            if p:
                votes[p] += 1
        for p in list(votes):
            if (W if r["site"] == "W" else K).get(p):
                votes[p] += 1
        r["pair"], r["votes"] = (votes.most_common(1)[0] if votes else (None, 0))
        r["n_pairs"] = len(votes)
        # date tokens: the UC copy's, filled from the Oxford copy where the UC OCR has none
        r["ym_from_ox"] = False
        if r["src"] == "both":
            for k in ("yr", "mo"):
                if r[k] is None and r["ox"][k] is not None:
                    r[k] = r["ox"][k]
                    r["ym_from_ox"] = True
    # carry year and month forward within each star
    yr = mo = None
    last_star = None
    for r in rows:
        if r["star"] != last_star:
            yr = mo = None
            last_star = r["star"]
        yr = r["yr"] or yr
        mo = r["mo"] or mo
        try:
            r["date"] = _iso(yr, mo, r["dy"]) if yr and mo else None
        except ValueError:
            r["date"] = None
    # Busch's corrections (p. 56)
    n_err = Counter()
    for (pg, date, field, old, new) in ERRATA:
        for r in rows:
            if r.get("page") is None or r["page"] - UC_PAGE_OFFSET != pg:
                continue
            if field in ("div", "sec") and r["date"] == date:
                scale = SCALE_W if r["site"] == "W" else SCALE_K
                divs = {r["pair"][0]} if r["pair"] else num_variants(r.get("div_raw") or "")
                secs = {r["pair"][1]} if r["pair"] else num_variants(r.get("sec_raw") or "")
                if field == "div" and any(abs(float(new) * scale - float(x)) <= PAIR_TOL for x in secs):
                    r["pair"] = (new, next(x for x in secs if abs(float(new) * scale - float(x)) <= PAIR_TOL))
                    r["erratum"] = f"p. {pg} division {old} -> {new}"
                    n_err[(pg, date, field)] += 1
                elif field == "sec" and any(abs(float(x) * scale - float(new)) <= PAIR_TOL for x in divs):
                    r["pair"] = (next(x for x in divs if abs(float(x) * scale - float(new)) <= PAIR_TOL), new)
                    r["erratum"] = f"p. {pg} seconds {old} -> {new}"
                    n_err[(pg, date, field)] += 1
            elif field == "date" and r["date"] == old:
                r["date"] = new
                r["erratum"] = f"p. {pg} date {old} -> {new}"
                n_err[(pg, date, field)] += 1
    # rows checked on the page images
    used = Counter()
    drop = set()
    for c in checks:
        kind, star, date = c[0], c[1], c[2]
        hits = [k for k, r in enumerate(rows) if r["star"] == star and r["date"] == date
                and (kind != "dup" or r["src"] == "ox")]
        if len(hits) != 1:
            continue
        k = hits[0]
        used[c] += 1
        r = rows[k]
        r["checked"] = kind
        if kind == "div":
            scale = SCALE_W if r["site"] == "W" else SCALE_K
            r["pair"] = (c[3], f"{round(float(c[3]) * scale, 2):.2f}")
            r["src_pair"] = "image"
        elif kind in ("dup", "misprint"):
            drop.add(k)
    left_out = [{"star": rows[k]["star"], "date": rows[k]["date"], "div_printed": rows[k].get("div_raw"),
                 "sec_printed": rows[k].get("sec_raw"), "reason": "printed division and seconds disagree, no correction by Busch"}
                for k in sorted(drop) if rows[k]["checked"] == "misprint"]
    rows = [r for k, r in enumerate(rows) if k not in drop]
    for r in rows:
        r["ok_pair"] = bool(r["pair"]) and abs(float(r["pair"][0]) * (SCALE_W if r["site"] == "W" else SCALE_K)
                                               - float(r["pair"][1])) <= PAIR_TOL
        r["t"] = t_days(r["date"]) if r["date"] else None
    return rows, {"used_checks": used, "errata_applied": n_err, "n_uc": len(A), "n_ox": len(B), "left_out": left_out}


def t_days(date):
    """Days from 1737-01-01 (the middle of the series) of a transcribed date ('.5' marks a two-night date)."""
    half = date.endswith(".5")
    d = dt.date.fromisoformat(date[:10])
    return (d - dt.date(1737, 1, 1)).days + (0.5 if half else 0.0)


SUM_CHECK_LIMIT = 1.5       # arcsec; a transcribed date whose Busch "Sum" departs more than this is looked at


def sum_column(r):
    """Busch's "Sum" for a row, when the OCR read his columns consistently (used only to check dates)."""
    v = r.get("signed") or []
    if r["site"] == "K":
        v = v[1:] if len(v) == 8 else v
    if len(v) != 7:
        return None
    sec, prec, lun, sol, ab, sm, red = v
    if abs(prec + lun + sol + ab - sm) <= 0.015 or abs(sec + sm - red) <= 0.015:
        return sm
    return None


def qa(rows):
    """Transcription checks: date order within each star, Busch's Sum as a smooth function of the date,
    and the (division, seconds) checksum. Returns the rows to look at on the page images."""
    flags = []
    by_star = defaultdict(list)
    for k, r in enumerate(rows):
        by_star[r["star"]].append(k)
    for s, ks in by_star.items():
        last = None
        for k in ks:
            r = rows[k]
            if r["date"] is None:
                flags.append((k, "no date"))
                continue
            t = t_days(r["date"])
            if last is not None and t <= last:
                flags.append((k, "date not after the previous row"))
            last = t
        pts = [(t_days(rows[k]["date"]), sum_column(rows[k]), k) for k in ks
               if rows[k]["date"] and sum_column(rows[k]) is not None]
        if len(pts) >= 15:
            t = np.array([p[0] for p in pts])
            y = np.array([p[1] for p in pts])
            cols = [np.ones_like(t), t, t * t]
            for P in (365.25, 182.62, 6798.4, 3399.2, 121.75):      # periods of Busch's terms, for this check only
                cols += [np.cos(2 * np.pi * t / P), np.sin(2 * np.pi * t / P)]
            X = np.array(cols).T
            keep = np.ones(len(t), bool)
            for _ in range(4):
                c, *_ = np.linalg.lstsq(X[keep], y[keep], rcond=None)
                res = y - X @ c
                keep = np.abs(res) < SUM_CHECK_LIMIT
            for (tt, yy, k), rr in zip(pts, res):
                if abs(rr) >= SUM_CHECK_LIMIT:
                    flags.append((k, f"Busch's Sum departs {rr:+.2f}\" from a smooth curve"))
    flags = [(k, w) for k, w in flags if rows[k].get("checked") != "ok"]
    for k, r in enumerate(rows):
        if not r["ok_pair"]:
            flags.append((k, "division and seconds disagree"))
        elif r["votes"] < 2 and r.get("checked") is None and r["src"] != "image" and not r.get("erratum"):
            flags.append((k, f"one source only ({r['src']})"))
        if r["src"] == "ox" and r.get("checked") is None:
            flags.append((k, "row read in the Oxford copy only"))
        if r.get("ym_from_ox") and r.get("checked") is None:
            flags.append((k, "year or month read in the Oxford copy only"))
    return flags


# Busch's numbers of observations per star used in his equations (text pp. 11-12, column (m), read on the images);
# he left out "such as Bradley himself marked as doubtful". Kew: 64 (the coefficient of x in his Kew equations, p. 16).
BUSCH_M = {"alpha Aur": 202, "psi UMa": 21, "iota Her": 64, "delta Per": 35, "alpha Per": 64, "46 Aur": 20,
           "eta UMa": 148, "9 Aur": 21, "gamma Dra": 291, "35 Cam": 39, "tau Per": 51, "gamma Per": 51,
           "beta Dra": 240, "lambda Cas": 39, "delta Aur": 34, "alpha Cas": 101, "gamma UMa": 60, "zeta UMa": 125,
           "xi Dra": 55, "18 Cam": 30, "epsilon UMa": 118, "beta Cas": 99, "beta UMa": 41, "Kew gamma Dra": 64}


def star_name(s):
    return "Kew gamma Dra" if s == KEW_STAR else STARS_P6[s][0]


# ---------------------------------------------------------------- the side of the arc dot (amendment 5d)
# The printed "Division of Microm." is unsigned: the distance of the star from the dot of the graduated arc at
# which the sector was set (Busch p. 3: "the star was south of the point ... by the difference of the two
# readings"). When a star crosses its dot the reading folds back through zero (Kew, 1726 June 19-23), and when
# precession carries a star past a 5' dot Bradley set the sector at the next one (zeta UMa, 1740). Busch's
# last two columns keep both facts: "Reduced to 1730" = s1 x seconds + 300" k + s2 x Sum, with s2 fixed per
# table (his sign for the star) and s1, k per row. Only these signs and dot steps are taken from his arithmetic;
# the values of his Sum (his model) never enter the fitted offsets (they decide the signs, by a margin of 15"). The southward offset from the table's fixed dot is
# y = s2 (s1 x division x scale + 300" k), up to one sign common to all stars (Busch p. 3: gamma Dra, s2 = s1 =
# +1, is south of its dot by the reading, so the common sign is +).
ARC_DOT = 300.0              # arcsec between dots of the arc (graduated to every 5', Busch p. 3)
SIDE_TOL = 0.02              # Busch's arithmetic as printed agrees to his rounding
SIDE_LOOSE = 2.0             # one source column misread or one slip in his addition ...
SIDE_GAP = 15.0              # ... accepted only if every other (s1, k) misses by more than this
# Rows whose last two columns neither OCR read consistently, read on the page images (star, date, Sum, Reduced
# as printed). Four disagree with Busch's own addition by a slip in print, not in the reading: eta UMa
# 1727-11-07 (1.00"), 1736-09-23 (0.10"), xi Dra 1728-04-17 (1.00"), epsilon UMa 1747-03-10 (20.00").
S3_SIDE_CHECKS = [
    (2, "1727-09-22", -33.37, 28.73), (4, "1727-09-27", -31.34, 113.62), (4, "1728-08-07", -25.22, 113.92),
    (5, "1727-10-24", -19.77, 6.91), (14, "1727-09-26", 47.86, 96.02), (15, "1747-03-10", -334.68, 138.96),
    (16, "1727-10-05", 45.16, 160.96), (17, "1727-11-07", 33.25, 188.49), (17, "1736-09-23", -108.42, 187.35),
    (19, "1728-02-27", -22.60, 88.65), (20, "1728-04-17", -24.65, 133.41), (20, "1729-08-24", 11.30, 133.07),
]
SIDE_IMAGE_LOOSE = 25.0      # for the image-read rows: the best (s1, k) within this, every other beyond 4 x it


def _sum_red(r):
    out = []
    for v in (r.get("signed"), (r.get("ox") or {}).get("signed")):
        if v and len(v) >= 3:
            out.append((v[-2], v[-1]))
    return out


def _side_fits(sec, pairs, s2):
    return sorted((abs(s1 * sec + ARC_DOT * k + s2 * sm - red), s1, k)
                  for sm, red in pairs for s1 in (1, -1) for k in range(-3, 4))


def assign_sides(rows, checks=None):
    """Sets r["s2"], r["s1"], r["k"], r["y_south"] (arcsec) and r["side_how"]; returns per-star counts."""
    checks = S3_SIDE_CHECKS if checks is None else checks
    img = {(s, d): (sm, red) for s, d, sm, red in checks}
    used = set()
    by = defaultdict(list)
    for r in rows:
        if r.get("pair") is not None and r.get("ok_pair", True):
            by[r["star"]].append(r)
    stats = {}
    for s, R in by.items():
        vote = Counter()
        for r in R:
            sec = float(r["pair"][1])
            if sec < 0.05:
                continue
            for s2 in (1, -1):
                if any(d <= SIDE_TOL for d, _, _ in _side_fits(sec, _sum_red(r), s2)):
                    vote[s2] += 1
        s2 = vote.most_common(1)[0][0]
        how = Counter()
        pending = []
        for r in R:
            sec = float(r["pair"][1])
            r["s2"], r["s1"], r["k"], r["side_how"] = s2, None, None, None
            exact = {(a, b) for d, a, b in _side_fits(sec, _sum_red(r), s2) if d <= SIDE_TOL}
            if len(exact) == 1 or (exact and sec < SIDE_TOL):
                (r["s1"], r["k"]), r["side_how"] = sorted(exact)[-1], "exact"
            else:
                pending.append(r)
        # a dot step is rare (one star, once): the other rows may use only the steps their star's exact rows show
        ks = {r["k"] for r in R if r["side_how"] == "exact"}
        for r in pending:
            sec = float(r["pair"][1])
            if (s, r["date"]) in img:
                used.add((s, r["date"]))
                f2 = [f for f in _side_fits(sec, [img[(s, r["date"])]], s2) if f[2] in ks]
                if f2[0][0] <= SIDE_IMAGE_LOOSE and all(d > 4 * f2[0][0] + SIDE_GAP for d, a, b in f2[1:]):
                    r["s1"], r["k"], r["side_how"] = f2[0][1], f2[0][2], "image"
            else:
                fits = [f for f in _side_fits(sec, _sum_red(r), s2) if f[2] in ks]
                if fits and fits[0][0] <= SIDE_LOOSE and all(d > SIDE_GAP for d, a, b in fits[1:] if (a, b) != fits[0][1:]):
                    r["s1"], r["k"], r["side_how"] = fits[0][1], fits[0][2], "loose"
        for r in R:
            if r["s1"] is not None:
                r["y_south"] = s2 * (r["s1"] * float(r["pair"][0]) * (SCALE_K if r["site"] == "K" else SCALE_W)
                                     + ARC_DOT * r["k"])
            else:
                r["y_south"] = None
            how[r["side_how"]] += 1
        stats[s] = {"s2": s2, "how": dict(how), "k": dict(Counter(r["k"] for r in R))}
    unused = set(img) - used
    if unused:
        raise ValueError(f"side checks not used: {sorted(unused)}")
    return stats


# ---------------------------------------------------------------- the model (README 4.7 S3 steps 2-6)

PERIOD_YEARS = [(1727, 1731), (1732, 1735), (1736, 1740), (1741, 1747)]    # Busch's collimation periods
ZENITH_LIMIT_DEG = 3.0
MIN_OBS = 40
TN_RANGE_D = (10 * 365.25, 30 * 365.25)
NUTATION_FLOOR = 0.06          # arcsec, README 4.7 S3 step 5(d)
RA_SHIFT_DEG = 0.5             # step 5(c)
SCALE_EPS = 1e-3               # the scale disjunct
IDENT_SIGMA_LIMIT = 0.2        # step 4
IDENT_CORR_LIMIT = 0.9


def dms(d, m, s):
    return d + m / 60 + s / 3600


def head_dec_deg(s):
    d, m, sec = HEAD_P[s]
    return 90.0 - (d + m / 60 + sec / 3600)


def latitude_from_stars():
    """The zenith's declination estimated from the data: the middle of the declination range of the 23 stars the
    Wanstead sector reached (its arc spans 12.5 deg about the zenith; Busch p. 3). Used only to select stars and
    for the refraction term's tan z."""
    decs = [head_dec_deg(s) for s in range(KEW_STAR)]
    return 0.5 * (min(decs) + max(decs))


def north_unit(ra_deg, dec_deg):
    a, d = math.radians(ra_deg), math.radians(dec_deg)
    return np.array([-math.sin(d) * math.cos(a), -math.sin(d) * math.sin(a), math.cos(d)])


def pole_vec(lon, lat):
    return np.array([math.cos(lat) * math.cos(lon), math.cos(lat) * math.sin(lon), math.sin(lat)])


def plane_basis(n):
    """Two unit vectors a, b with (a, b, n) right-handed."""
    ref = np.array([0.0, 0.0, 1.0]) if abs(n[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    a = np.cross(ref, n)
    a /= np.linalg.norm(a)
    return a, np.cross(n, a)


def period_index(date):
    y = int(date[:4])
    return next(k for k, (lo, hi) in enumerate(PERIOD_YEARS) if lo <= y <= hi)


class Data:
    """Wanstead rows of the selected stars as arrays."""

    def __init__(self, rows, stars, ra_shift_deg=0.0, phi=None):
        self.stars = list(stars)
        self.phi = latitude_from_stars() if phi is None else phi
        sel = [r for r in rows if r["star"] in self.stars and r["site"] == "W" and r.get("y_south") is not None]
        self.rows = sel
        self.s = np.array([self.stars.index(r["star"]) for r in sel])
        self.t = np.array([r["t_obs"] for r in sel])
        self.y = np.array([r["y_south"] for r in sel])                       # southward, arcsec
        self.p = np.array([period_index(r["date"]) for r in sel])
        self.ns = len(self.stars)
        self.e = np.array([north_unit(dms(*STARS_P6[s][1]) + ra_shift_deg, head_dec_deg(s)) for s in self.stars])
        self.tanz = np.array([math.tan(math.radians(head_dec_deg(s) - self.phi)) for s in self.stars])


def design(D, lon, lat, P_Y, T_N, with_I=True, mask=None):
    """Columns of the linear part for given nonlinear parameters. Returns X and a dict of named column indices."""
    s, t = D.s, D.t
    if mask is not None:
        s, t = s[mask], t[mask]
    n = len(t)
    tau = t / 3652.5
    th = 2 * np.pi * t / P_Y
    cols, names = [], {}

    def add(name, v):
        names[name] = len(cols)
        cols.append(v)

    nvec = pole_vec(lon, lat)
    a, b = plane_basis(nvec)
    ea = D.e[s] @ a
    eb = D.e[s] @ b
    # kappa u(t) = A (cos th a + sin th b) + B (cos th b - sin th a); the reading grows southward, the
    # displacement kappa e.u is northward: minus sign
    add("A", -(np.cos(th) * ea + np.sin(th) * eb))
    add("B", -(np.cos(th) * eb - np.sin(th) * ea))
    for k in range(D.ns):
        m = (s == k).astype(float)
        add(f"c{k}", m)
        add(f"a{k}", m * tau)
        add(f"b{k}", m * tau ** 2)
        add(f"nc{k}", m * np.cos(2 * np.pi * t / T_N))
        add(f"ns{k}", m * np.sin(2 * np.pi * t / T_N))
        add(f"hc{k}", m * np.cos(2 * th))
        add(f"hs{k}", m * np.sin(2 * th))
    p = D.p if mask is None else D.p[mask]
    for k in range(1, 4):
        if np.any(p == k):
            add(f"d{k}", (p == k).astype(float))
    if with_I:
        add("Ic", np.cos(th))
        add("Is", np.sin(th))
    tz = D.tanz[s]
    add("Jc", tz * np.cos(th))
    add("Js", tz * np.sin(th))
    return np.array(cols).T, names


def identifiability(D, P_Y, n_pole=24, tn_grid=(3652.5, 7305.0, 10957.5)):
    """README 4.7 S3 step 4: from the dates, positions and counts only (no readings), the expected sigma(kappa) for
    1" per observation and the correlation of kappa with the instrument's yearly term, over a grid of poles and
    T_N (the plane's orientation is not known before the fit; the worst case decides)."""
    worst = {"sigma_kappa": 0.0, "corr_I": 0.0}
    rows = []
    for i in range(n_pole):
        for j in range(n_pole // 2):
            lon = 2 * np.pi * (i + 0.5) / n_pole
            lat = np.arcsin(-1 + 2 * (j + 0.5) / (n_pole // 2))
            for T_N in tn_grid:
                X, nm = design(D, lon, lat, P_Y, T_N)
                C = np.linalg.pinv(X.T @ X)
                # kappa along A (the in-plane phase is free; by symmetry A and B behave alike)
                sA = math.sqrt(C[nm["A"], nm["A"]])
                sB = math.sqrt(C[nm["B"], nm["B"]])
                cI = max(abs(C[nm[x], nm[y]]) / math.sqrt(C[nm[x], nm[x]] * C[nm[y], nm[y]])
                         for x in ("A", "B") for y in ("Ic", "Is"))
                sk = max(sA, sB)
                rows.append((lon, lat, T_N, sk, cI))
                worst["sigma_kappa"] = max(worst["sigma_kappa"], sk)
                worst["corr_I"] = max(worst["corr_I"], cI)
    arr = np.array([r[3:] for r in rows])
    return {"worst_sigma_kappa": worst["sigma_kappa"], "worst_corr_kappa_I": worst["corr_I"],
            "median_sigma_kappa": float(np.median(arr[:, 0])), "median_corr_kappa_I": float(np.median(arr[:, 1])),
            "n_grid": len(rows), "keep_I": worst["sigma_kappa"] <= IDENT_SIGMA_LIMIT and worst["corr_I"] <= IDENT_CORR_LIMIT}


def sun_ra_zero(rows, P):
    """The Sun's right ascension at t = 0 from the dates alone: the sector stars were observed at night, so on
    average a star culminated near midnight, when the Sun's R.A. was the star's plus 180 deg. alpha_sun(t) =
    lam0 + 360 t / P (a uniform turn; its nonuniformity, a few degrees, moves culmination by minutes)."""
    ang = []
    for r in rows:
        if r["site"] != "W":
            continue
        ra = dms(*STARS_P6[r["star"]][1])
        ang.append(math.radians(ra - 180.0 - 360.0 * t_days(r["date"]) / P))
    return math.degrees(math.atan2(np.mean(np.sin(ang)), np.mean(np.cos(ang)))) % 360.0


def culmination_times(rows, P, lam0, convention):
    """t at the star's culmination, in days from 1737-01-01 0h. convention 'astronomical': the day of observation
    runs from noon to noon (the astronomers' day of Bradley's time); 'civil': from midnight to midnight."""
    for r in rows:
        ra = dms(*STARS_P6[r["star"]][1]) if r["star"] != KEW_STAR else dms(*STARS_P6[21][1])
        t = t_days(r["date"])
        h = ((ra - (lam0 + 360.0 * t / P)) % 360.0) / 360.0       # culmination, in days after local noon
        r["t_obs"] = t + 0.5 + h - (1.0 if (convention == "civil" and h >= 0.5) else 0.0)
    return rows


def _solve(X, y, w):
    sw = np.sqrt(w)
    beta, *_ = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)
    return beta


def fit_common(D, start, with_I=True, w=None, mask=None, bounds_PY=(300.0, 430.0)):
    """Weighted least squares with the linear parameters projected out (variable projection); the nonlinear ones
    are the plane's pole (lon, lat), the period P_Y and the long period T_N."""
    from scipy.optimize import least_squares
    m = np.ones(len(D.t), bool) if mask is None else mask
    w = np.ones(len(D.t)) if w is None else w
    y, ww = D.y[m], w[m]

    def res(q):
        X, _ = design(D, q[0], q[1], q[2], q[3], with_I, m)
        beta = _solve(X, y, ww)
        return (y - X @ beta) * np.sqrt(ww)

    lo = [-np.inf, -np.pi / 2, bounds_PY[0], TN_RANGE_D[0]]
    hi = [np.inf, np.pi / 2, bounds_PY[1], TN_RANGE_D[1]]
    q0 = np.clip(np.array(start, float), np.array(lo) + 1e-9, np.array(hi) - 1e-9)
    sol = least_squares(res, q0, bounds=(lo, hi), x_scale=[0.05, 0.05, 1.0, 300.0], xtol=1e-12, ftol=1e-12)
    q = sol.x
    X, nm = design(D, q[0], q[1], q[2], q[3], with_I, m)
    beta = _solve(X, y, ww)
    r = y - X @ beta
    return {"q": q, "beta": beta, "names": nm, "resid": r, "chi2": float(np.sum(r ** 2 * ww)), "n": int(m.sum()),
            "k": X.shape[1] + 4}


def start_grid(D, P0, with_I=True, w=None, mask=None, n_pole=24):
    best = None
    for i in range(n_pole):
        for j in range(n_pole // 2):
            lon = 2 * np.pi * (i + 0.5) / n_pole
            lat = np.arcsin(-1 + 2 * (j + 0.5) / (n_pole // 2))
            for T_N in (4000.0, 6800.0, 9500.0):
                m = np.ones(len(D.t), bool) if mask is None else mask
                ww = (np.ones(len(D.t)) if w is None else w)[m]
                X, _ = design(D, lon, lat, P0, T_N, with_I, m)
                beta = _solve(X, D.y[m], ww)
                c2 = float(np.sum((D.y[m] - X @ beta) ** 2 * ww))
                if best is None or c2 < best[0]:
                    best = (c2, [lon, lat, P0, T_N])
    return best[1]


def kappa_and_cov(D, fit, with_I=True, w=None, mask=None):
    """kappa = |(A, B)| and its sigma from the full (linear + nonlinear) covariance, scaled by sqrt(chi2_nu) > 1."""
    m = np.ones(len(D.t), bool) if mask is None else mask
    w = np.ones(len(D.t)) if w is None else w
    q, beta, nm = fit["q"], fit["beta"], fit["names"]
    ww = w[m]

    def model(par):
        X, _ = design(D, par[0], par[1], par[2], par[3], with_I, m)
        return X @ par[4:]

    p0 = np.concatenate([q, beta])
    J = np.empty((m.sum(), len(p0)))
    base = model(p0)
    steps = np.concatenate([[1e-6, 1e-6, 1e-4, 1e-1], np.full(len(beta), 1e-6)])
    for k in range(len(p0)):
        pp = p0.copy()
        pp[k] += steps[k]
        J[:, k] = (model(pp) - base) / steps[k]
    Jw = J * np.sqrt(ww)[:, None]
    C = np.linalg.pinv(Jw.T @ Jw)
    dof = fit["n"] - int(np.linalg.matrix_rank(Jw))   # a half can lack a period: columns then dependent
    chi2nu = fit["chi2"] / dof
    C *= max(1.0, chi2nu)
    A, B = beta[nm["A"]], beta[nm["B"]]
    kap = math.hypot(A, B)
    g = np.zeros(len(p0))
    g[4 + nm["A"]], g[4 + nm["B"]] = A / kap, B / kap
    sk = math.sqrt(g @ C @ g)
    sP = math.sqrt(C[2, 2])
    return {"kappa": kap, "sigma_kappa": sk, "chi2_nu": chi2nu, "dof": dof, "P_Y": q[2], "sigma_P_Y": sP, "cov": C}


# ---------------------------------------------------------------- the procedure of README 4.7 S3 steps 1-8

MAD_K = 1.4826
CLIP_SIGMA = 5.0
CLIP_MAX_FRAC = 0.02
SIM_SEED = 20261224


def select_stars(rows, phi):
    """Step 1: Wanstead stars within 3 deg of the zenith with at least 40 usable observations."""
    n = Counter(r["star"] for r in rows if r["site"] == "W" and r.get("y_south") is not None)
    return [s for s in range(KEW_STAR) if abs(head_dec_deg(s) - phi) <= ZENITH_LIMIT_DEG and n[s] >= MIN_OBS]


def dropped_fraction(rows, info, s):
    """Step 9: rows of star s printed but not usable (misprinted division/seconds, or no side of the dot)."""
    printed = sum(1 for r in rows if r["star"] == s) + sum(1 for x in info["left_out"] if x["star"] == s)
    lost = sum(1 for x in info["left_out"] if x["star"] == s) + sum(
        1 for r in rows if r["star"] == s and r.get("y_south") is None)
    return lost / printed, lost, printed


def _period_weights(D, resid, mask):
    w = np.ones(len(D.t))
    for p in range(4):
        m = mask & (D.p == p)
        if m.sum() > 2:
            w[D.p == p] = 1.0 / float(np.mean(resid[m] ** 2))
    return w


def _full_resid(D, fit, with_I):
    q = fit["q"]
    X, _ = design(D, q[0], q[1], q[2], q[3], with_I)
    return D.y - X @ fit["beta"]


def fit_procedure(D, P0, with_I=False, start=None):
    """Step 5: unweighted fit, weights from each period's scatter, refit, the common clipping rule once, weights
    recomputed from the clipped refit (the one iteration), final fit."""
    allm = np.ones(len(D.t), bool)
    st = start_grid(D, P0, with_I) if start is None else start
    f0 = fit_common(D, st, with_I)
    w1 = _period_weights(D, _full_resid(D, f0, with_I), allm)
    f1 = fit_common(D, f0["q"], with_I, w=w1)
    r1 = _full_resid(D, f1, with_I) * np.sqrt(w1)
    mad = MAD_K * float(np.median(np.abs(r1 - np.median(r1))))
    keep = np.abs(r1) <= CLIP_SIGMA * mad
    frac = 1.0 - keep.mean()
    if frac > CLIP_MAX_FRAC:
        return {"stopped": True, "clipped_fraction": frac}
    w2 = _period_weights(D, _full_resid(D, f1, with_I), keep)
    f2 = fit_common(D, f1["q"], with_I, w=w2, mask=keep)
    k = kappa_and_cov(D, f2, with_I, w=w2, mask=keep)
    return {"stopped": False, "fit": f2, "w": w2, "mask": keep, "clipped": int((~keep).sum()),
            "clipped_fraction": float(frac), **k}


def star_kappas(D, res, with_I=False):
    """Step 5(b): each star's own kappa_s, with the common parameters (pole, P_Y, T_N, collimation steps,
    refraction term) held at the common fit; the star's own terms (c, a, b, N, H) are refitted with it."""
    f, w, m = res["fit"], res["w"], res["mask"]
    q, beta, nm = f["q"], f["beta"], f["names"]
    X, _ = design(D, q[0], q[1], q[2], q[3], with_I)
    kap = res["kappa"]
    A, B = beta[nm["A"]], beta[nm["B"]]
    shape = (X[:, nm["A"]] * A + X[:, nm["B"]] * B) / kap           # the common law per unit kappa
    out = []
    for k in range(D.ns):
        own = [nm[f"{x}{k}"] for x in ("c", "a", "b", "nc", "ns", "hc", "hs")] + [nm["A"], nm["B"]]
        other = [j for j in range(X.shape[1]) if j not in own]
        sm = m & (D.s == k)
        y = D.y[sm] - X[sm][:, other] @ beta[other]
        Z = np.column_stack([shape[sm]] + [X[sm][:, j] for j in own[:-2]])
        ww = w[sm]
        sw = np.sqrt(ww)
        sol, *_ = np.linalg.lstsq(Z * sw[:, None], y * sw, rcond=None)
        r = y - Z @ sol
        dof = len(y) - Z.shape[1]
        chi2nu = float(np.sum(r ** 2 * ww)) / dof
        C = np.linalg.pinv((Z * sw[:, None]).T @ (Z * sw[:, None])) * max(1.0, chi2nu)
        out.append({"star": D.stars[k], "name": star_name(D.stars[k]), "n": int(sm.sum()), "kappa": float(sol[0]),
                    "sigma": float(math.sqrt(C[0, 0])), "chi2_nu": chi2nu})
    return out


def external_scatter(ks):
    """s_ext^2 = weighted variance of kappa_s minus the weighted mean of their formal variances (>= 0)."""
    w = np.array([1 / x["sigma"] ** 2 for x in ks])
    v = np.array([x["kappa"] for x in ks])
    mean = float(np.sum(w * v) / np.sum(w))
    var = float(np.sum(w * (v - mean) ** 2) / np.sum(w))
    formal = float(np.sum(w * np.array([x["sigma"] ** 2 for x in ks])) / np.sum(w))
    return math.sqrt(max(0.0, var - formal)), mean


def obliquity_deg(q):
    n = pole_vec(q[0], q[1])
    a = math.degrees(math.acos(max(-1.0, min(1.0, n[2]))))
    return min(a, 180.0 - a)


def kew_kappa(rows, res, phi):
    """Step 7: gamma Draconis at Kew alone, pole and P_Y held at the Wanstead fit, no instrument and no
    refraction term (one star cannot separate either from its yearly motion); slow drift a quadratic (the
    series spans two years: a 10-30 year term cannot be told from the quadratic, so N is not fitted);
    half-year term free. Named premise: Molyneux's instrument had no yearly change of its own."""
    R = [r for r in rows if r["star"] == KEW_STAR and r.get("y_south") is not None]
    t = np.array([r["t_obs"] for r in R])
    y = np.array([r["y_south"] for r in R])
    q = res["fit"]["q"]
    n = pole_vec(q[0], q[1])
    a, b = plane_basis(n)
    e = north_unit(dms(*STARS_P6[21][1]), head_dec_deg(KEW_STAR))
    ea, eb = e @ a, e @ b
    th = 2 * np.pi * t / q[2]
    tau = (t - t.mean()) / 3652.5
    X = np.column_stack([-(np.cos(th) * ea + np.sin(th) * eb), -(np.cos(th) * eb - np.sin(th) * ea),
                         np.ones_like(t), tau, tau ** 2, np.cos(2 * th), np.sin(2 * th)])

    def solve(mask):
        sol, *_ = np.linalg.lstsq(X[mask], y[mask], rcond=None)
        return sol, y[mask] - X[mask] @ sol

    m = np.ones(len(t), bool)
    sol, r = solve(m)
    mad = MAD_K * float(np.median(np.abs(r - np.median(r))))
    keep = np.abs(y - X @ sol) <= CLIP_SIGMA * mad
    frac = 1.0 - keep.mean()
    sol, r = solve(keep)
    dof = int(keep.sum()) - X.shape[1]
    s2 = float(np.sum(r ** 2)) / dof
    C = np.linalg.pinv(X[keep].T @ X[keep]) * s2
    kap = math.hypot(sol[0], sol[1])
    g = np.array([sol[0] / kap, sol[1] / kap])
    sk = math.sqrt(g @ C[:2, :2] @ g)
    return {"kappa": kap, "sigma": sk, "n": int(keep.sum()), "clipped": int((~keep).sum()),
            "clipped_fraction": float(frac), "rms": math.sqrt(s2), "first": R[0]["date"], "last": R[-1]["date"]}


def calendar_check(rows, D, res, with_I=False):
    """Step 1's calendar check, after the fit: (i) the mean residual of the readings dated 1 January - 24 March
    against the rest (an Old-Style year count, the year beginning on 25 March, would print them with the year
    before: the slow terms would leave a step); (ii) the fit repeated with those dates moved one year later,
    as an Old-Style count would require: chi2 compared."""
    m = res["mask"]
    r = _full_resid(D, res["fit"], with_I)
    early = np.array([(int(x["date"][5:7]) < 3) or (x["date"][5:7] == "03" and float(x["date"][8:]) < 25)
                      for x in D.rows])
    w = res["w"]
    def wmean(sel):
        return float(np.sum(r[sel] * w[sel]) / np.sum(w[sel])), float(1 / math.sqrt(np.sum(w[sel])))
    a, sa = wmean(m & early)
    b, sb = wmean(m & ~early)
    return {"n_early": int((m & early).sum()), "diff": a - b, "sigma": math.hypot(sa, sb), "early": early}


def simulate(D, res, kappa_true=20.0, I_amp=0.2, seed=SIM_SEED, with_I=False):
    """Step 8: readings at Bradley's dates and stars from the fitted slow terms, collimation steps and refraction
    term, with a chosen kappa, a common yearly instrument term of the size named in the disjunct (0.2") that the
    fit does not model, and noise of each period's fitted scatter; fitted by the same code."""
    rng = np.random.default_rng(seed)
    f = res["fit"]
    q, beta, nm = f["q"], f["beta"], f["names"]
    X, _ = design(D, q[0], q[1], q[2], q[3], with_I)
    b2 = beta.copy()
    b2[nm["A"]] *= kappa_true / res["kappa"]
    b2[nm["B"]] *= kappa_true / res["kappa"]
    th = 2 * np.pi * D.t / q[2]
    y = X @ b2 + I_amp * np.cos(th + 1.0) + rng.normal(0.0, 1.0, len(D.t)) / np.sqrt(res["w"])
    Ds = Data.__new__(Data)
    Ds.__dict__.update(D.__dict__)
    Ds.y = y
    r = fit_procedure(Ds, q[2], with_I, start=list(q))
    return {"kappa_true": kappa_true, "kappa": r.get("kappa"), "sigma": r.get("sigma_kappa"),
            "within_5sigma": (not r["stopped"]) and abs(r["kappa"] - kappa_true) <= 5 * r["sigma_kappa"],
            "P_Y": r.get("P_Y"), "P_true": q[2]}


def aberration_loop(rows, info, P_S2, P_S2_interval):
    """Steps 1-8 on transcribed rows (after `build`). P_S2: S2's sidereal year (the Sun's turn among the stars),
    used only to place the culminations in the year and as the yearly fit's starting period."""
    side = assign_sides(rows)
    phi = latitude_from_stars()
    lam0 = sun_ra_zero(rows, P_S2)
    stars = select_stars(rows, phi)
    drops = {star_name(s): dropped_fraction(rows, info, s) for s in stars}
    left_for_drops = [s for s in stars if drops[star_name(s)][0] > CLIP_MAX_FRAC]
    stars = [s for s in stars if s not in left_for_drops]

    culmination_times(rows, P_S2, lam0, "astronomical")
    D = Data(rows, stars, phi=phi)
    ident = identifiability(D, P_S2)
    with_I = ident["keep_I"]

    # the day convention, decided by chi2 under the same weights and clipping (those of the astronomical fit)
    culmination_times(rows, P_S2, lam0, "astronomical")
    D = Data(rows, stars, phi=phi)
    res = fit_procedure(D, P_S2, with_I)
    if res["stopped"]:
        return {"stopped": True, "why": "clipping", **res}
    culmination_times(rows, P_S2, lam0, "civil")
    Dc = Data(rows, stars, phi=phi)
    fc = fit_common(Dc, res["fit"]["q"], with_I, w=res["w"], mask=res["mask"])
    conv_chi2 = {"astronomical": res["fit"]["chi2"], "civil": fc["chi2"]}
    use = min(conv_chi2, key=conv_chi2.get)
    culmination_times(rows, P_S2, lam0, use)
    if use == "civil":
        D = Data(rows, stars, phi=phi)
        res = fit_procedure(D, P_S2, with_I)
        if res["stopped"]:
            return {"stopped": True, "why": "clipping", **res}
    q0 = list(res["fit"]["q"])

    # floor (a): the two halves
    halves = {}
    for name, keep in (("1727-1737", lambda r: int(r["date"][:4]) <= 1737),
                       ("1738-1747", lambda r: int(r["date"][:4]) >= 1738)):
        Dh = Data([r for r in rows if keep(r)], stars, phi=phi)
        rh = fit_procedure(Dh, P_S2, with_I, start=q0)
        halves[name] = {"n": len(Dh.t), "kappa": rh.get("kappa"), "sigma": rh.get("sigma_kappa"),
                        "stopped": rh["stopped"]}
        if rh["stopped"]:
            return {"stopped": True, "why": f"clipping in the half {name}", "clipped_fraction": rh["clipped_fraction"]}
    floor_a = abs(halves["1727-1737"]["kappa"] - halves["1738-1747"]["kappa"])
    # reported beside it, not in the floor: each half with the pole, P_Y and T_N held at the common fit
    for name, keep in (("1727-1737", lambda r: int(r["date"][:4]) <= 1737),
                       ("1738-1747", lambda r: int(r["date"][:4]) >= 1738)):
        Dh = Data([r for r in rows if keep(r)], stars, phi=phi)
        X, nm = design(Dh, q0[0], q0[1], q0[2], q0[3], with_I)
        sol, *_ = np.linalg.lstsq(X, Dh.y, rcond=None)
        rr = Dh.y - X @ sol
        C = np.linalg.pinv(X.T @ X) * float(np.sum(rr ** 2)) / (len(rr) - np.linalg.matrix_rank(X))
        A, B = sol[nm["A"]], sol[nm["B"]]
        kh = math.hypot(A, B)
        g = np.zeros(len(sol))
        g[nm["A"]], g[nm["B"]] = A / kh, B / kh
        halves[name]["held_kappa"], halves[name]["held_sigma"] = kh, math.sqrt(g @ C @ g)
    # floor (b): external scatter of the per-star kappas
    ks = star_kappas(D, res, with_I)
    s_ext, kmean = external_scatter(ks)
    # floor (c): right ascensions moved by +-0.5 deg
    shifts = {}
    for sgn in (1, -1):
        Ds = Data(rows, stars, ra_shift_deg=sgn * RA_SHIFT_DEG, phi=phi)
        shifts[sgn] = fit_procedure(Ds, P_S2, with_I, start=q0)["kappa"]
    floor_c = max(abs(v - res["kappa"]) for v in shifts.values())
    # a common shift is a rotation about the celestial pole, which the fitted pole absorbs exactly: the
    # pre-registered (c) is zero by construction. Reported beside it, not in the floor: shifts of +-0.5 deg
    # alternating in sign along the stars' order in right ascension.
    alt_shift = {}
    for sgn in (1, -1):
        Ds = Data(rows, stars, phi=phi)
        Ds.e = np.array([north_unit(dms(*STARS_P6[s][1]) + sgn * (-1) ** i * RA_SHIFT_DEG, head_dec_deg(s))
                         for i, s in enumerate(stars)])
        alt_shift[sgn] = fit_common(Ds, q0, with_I, w=res["w"], mask=res["mask"])
        alt_shift[sgn] = kappa_and_cov(Ds, alt_shift[sgn], with_I, w=res["w"], mask=res["mask"])["kappa"]
    ra_alternating = max(abs(v - res["kappa"]) for v in alt_shift.values())
    delta = floor_a + s_ext + floor_c + NUTATION_FLOOR

    kap, sk = res["kappa"], res["sigma_kappa"]
    for x in ks:
        x["limit"] = 5 * x["sigma"] + delta
        x["pass"] = abs(x["kappa"] - kap) <= x["limit"]
    lo = (kap - (5 * sk + delta)) * (1 - SCALE_EPS)
    hi = (kap + (5 * sk + delta)) * (1 + SCALE_EPS)

    q = res["fit"]["q"]
    kew = kew_kappa(rows, res, phi)
    cal = calendar_check(rows, D, res, with_I)
    # the Old-Style year count as an alternative: the year began on 25 March, so 1 January - 24 March printed
    # with a year's number belong one year later than the New-Style reading of the same number
    alt = []
    for r in rows:
        r2 = dict(r)
        if r2["date"] and r2["site"] == "W" and ((int(r2["date"][5:7]) < 3) or (r2["date"][5:7] == "03" and
                                                                              float(r2["date"][8:]) < 25)):
            r2["t_obs"] = r["t_obs"] + 365.25
        alt.append(r2)
    Dalt = Data(alt, stars, phi=phi)
    falt = fit_common(Dalt, q0, with_I, w=res["w"], mask=res["mask"])
    sim = simulate(D, res, with_I=with_I)
    # S2's year places each culmination within its day; moved by one day, kappa moves by (same weights and mask):
    s2_sens = {}
    for dP in (1.0, -1.0):
        culmination_times(rows, P_S2 + dP, lam0, use)
        Dp = Data(rows, stars, phi=phi)
        fp = fit_common(Dp, q0, with_I, w=res["w"], mask=res["mask"])
        s2_sens[f"{dP:+.0f}"] = kappa_and_cov(Dp, fp, with_I, w=res["w"], mask=res["mask"])["kappa"] - kap
    culmination_times(rows, P_S2, lam0, use)

    return {
        "stopped": False, "phi_deg": phi, "lambda0_deg": lam0, "convention": use,
        "convention_chi2": conv_chi2,
        "stars": [star_name(s) for s in stars], "star_ids": stars, "left_for_drops": [star_name(s) for s in left_for_drops],
        "drops": drops, "side": {star_name(s): v for s, v in side.items()},
        "identifiability": ident, "with_I": with_I,
        "n": res["fit"]["n"], "clipped": res["clipped"], "clipped_fraction": res["clipped_fraction"],
        "chi2_nu": res["chi2_nu"], "rms_by_period": [float(1 / math.sqrt(v)) for v in
                                                      [res["w"][D.p == p][0] if np.any(D.p == p) else np.nan for p in range(4)]],
        "kappa": kap, "sigma_kappa": sk, "P_Y": res["P_Y"], "sigma_P_Y": res["sigma_P_Y"], "T_N_days": float(q[3]),
        "pole_ra_deg": math.degrees(q[0]) % 360, "pole_dec_deg": math.degrees(q[1]), "obliquity_deg": obliquity_deg(q),
        "halves": halves, "floor": {"a_halves": floor_a, "b_s_ext": s_ext, "c_ra": floor_c, "d_nutation": NUTATION_FLOOR,
                                    "delta": delta, "ra_shift_kappa": {"+0.5": shifts[1], "-0.5": shifts[-1]},
                                    "ra_alternating_reported": ra_alternating},
        "per_star": ks, "weighted_mean_kappa_s": kmean, "common_law_pass": all(x["pass"] for x in ks),
        "common_law_worst_ratio": max(abs(x["kappa"] - kap) / x["limit"] for x in ks),
        "kappa_lo": lo, "kappa_hi": hi,
        "kew": kew, "kew_in_interval": lo <= kew["kappa"] <= hi,
        "P_Y_in_S2_interval": P_S2_interval[0] <= res["P_Y"] <= P_S2_interval[1],
        "calendar": {"n_early": cal["n_early"], "diff": cal["diff"], "sigma": cal["sigma"],
                     "old_style_chi2": falt["chi2"],
                     "new_style_chi2": res["fit"]["chi2"]},
        "simulation": sim,
        "s2_year_sensitivity": {"dkappa_by_dP": s2_sens, "max_abs": max(abs(v) for v in s2_sens.values())},
        "push_vs_sun": push_vs_sun(res),
        "_D": D, "_res": res,
    }


# ---------------------------------------------------------------- amendment 5f: the push against the Sun

T0_S3 = dt.datetime(1737, 1, 1)   # t = 0 of the S3 fit (days from 1737-01-01 0h, New Style)
JULIAN_SHIFT_D = 11               # Old Style dates of the 1730s run 11 days behind New Style (reported alternative)
PHASE_MC = 2000
PHASE_SEED = 20261226


def sun_place(when):
    """The Sun's direction in equatorial coordinates of date on a given date (cited: Astronomical Almanac
    low-precision formula, about 0.01 deg; README 4.7 amendment 5f)."""
    n = (when - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400.0
    L = 280.460 + 0.9856474 * n
    g = math.radians(357.528 + 0.9856003 * n)
    lam = math.radians(L + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    eps = math.radians(23.439 - 0.0000004 * n)
    return np.array([math.cos(lam), math.cos(eps) * math.sin(lam), math.sin(eps) * math.sin(lam)])


def _push_angles(lon, lat, P_Y, A, B, shift_d=0.0, step_d=2):
    """Angle from the Sun to the fitted push u(t), measured about the plane's pole (positive = the sense in
    which the Sun moves), every step_d days over one year; and the Sun's largest angle from the plane."""
    nvec = pole_vec(lon, lat)
    a, b = plane_basis(nvec)
    angs, off = [], []
    for day in np.arange(0.0, 365.0, step_d):
        t = day + 0.5
        th = 2 * math.pi * t / P_Y
        u = (A * math.cos(th) - B * math.sin(th)) * a + (A * math.sin(th) + B * math.cos(th)) * b
        u /= np.linalg.norm(u)
        s = sun_place(T0_S3 + dt.timedelta(days=float(t) + shift_d))
        off.append(math.degrees(math.asin(min(1.0, abs(float(s @ nvec))))))
        s_in = s - (s @ nvec) * nvec
        s_in /= np.linalg.norm(s_in)
        angs.append(math.atan2(float(np.cross(s_in, u) @ nvec), float(s_in @ u)))
    angs = np.array(angs)
    mean = math.degrees(math.atan2(np.mean(np.sin(angs)), np.mean(np.cos(angs))))
    s0, s1 = sun_place(T0_S3), sun_place(T0_S3 + dt.timedelta(days=10))
    sense = float(np.sign(np.cross(s0, s1) @ nvec))
    days = np.arange(0.0, 365.0, step_d) + 0.5
    series = [[float(d), float(math.degrees(x) * sense)] for d, x in zip(days, angs)]
    return mean * sense, float(np.degrees(np.ptp(np.unwrap(angs)))), max(off), series


EQUINOX_DAY = 79.5          # 20.5 March 1737 (New Style), days from 1 January: the March equinox (cited, README 4.7, 5f)
EQUINOX_RANGE_D = 1.5       # allowed error of that date either way


def _push_angle_uniform_sun(lon, lat, P_Y, A, B, t_eq):
    """The same angle with only the equinox date: the Sun moving uniformly along the fitted plane, starting at
    the plane's node on the equator (the plane of the sky's turning) at t_eq. No solar formula is used."""
    nvec = pole_vec(lon, lat)
    a, b = plane_basis(nvec)
    e = np.cross(np.array([0.0, 0.0, 1.0]), nvec)
    e /= np.linalg.norm(e)
    angs = []
    for day in np.arange(0.0, 365.0, 5.0):
        t = day + 0.5
        th = 2 * math.pi * t / P_Y
        u = (A * math.cos(th) - B * math.sin(th)) * a + (A * math.sin(th) + B * math.cos(th)) * b
        ph = 2 * math.pi * (t - t_eq) / P_Y
        s = e * math.cos(ph) + np.cross(nvec, e) * math.sin(ph)
        angs.append(math.atan2(float(np.cross(s, u) @ nvec), float(s @ u)))
    return math.degrees(math.atan2(np.mean(np.sin(angs)), np.mean(np.cos(angs))))


def push_vs_sun(res):
    """README 4.7 amendment 5f (post hoc): which way the fitted push points relative to the Sun on the same dates.
    Parallax of an observer whose position changes predicts 0 deg (the push along the Sun's direction); an observer
    whose velocity turns with the Sun's yearly drift predicts -90 deg (90 deg behind the Sun in the sense of its
    drift, i.e. west of it). The fit's covariance is sampled for the uncertainty."""
    q, beta, nm, C = res["fit"]["q"], res["fit"]["beta"], res["fit"]["names"], res["cov"]
    A, B = beta[nm["A"]], beta[nm["B"]]
    ang, spread, off, series = _push_angles(q[0], q[1], q[2], A, B)
    ang_j = _push_angles(q[0], q[1], q[2], A, B, shift_d=JULIAN_SHIFT_D)[0]
    idx = [0, 1, 2, 4 + nm["A"], 4 + nm["B"]]
    sub = C[np.ix_(idx, idx)]
    rng = np.random.default_rng(PHASE_SEED)
    draws = rng.multivariate_normal([q[0], q[1], q[2], A, B], sub, size=PHASE_MC)
    mc = np.array([_push_angles(*d, step_d=10)[::2] for d in draws])
    uni = _push_angle_uniform_sun(q[0], q[1], q[2], A, B, EQUINOX_DAY)
    uni_range = [_push_angle_uniform_sun(q[0], q[1], q[2], A, B, EQUINOX_DAY + k * EQUINOX_RANGE_D) for k in (-1, 1)]
    mc_uni = np.array([_push_angle_uniform_sun(*d, EQUINOX_DAY) for d in draws[:500]])
    return {"angle_deg": ang, "sigma_angle_deg": float(np.std(mc[:, 0])), "spread_over_year_deg": spread,
            "angle_if_julian_deg": ang_j,
            "per_date_deg": series[::4],
            "uniform_sun_from_equinox": {"angle_deg": uni, "sigma_angle_deg": float(np.std(mc_uni)),
                                         "angle_range_for_equinox_error_deg": sorted(uni_range),
                                         "equinox_day": EQUINOX_DAY, "equinox_error_d": EQUINOX_RANGE_D,
                                         "note": "no solar formula: the Sun moves uniformly along the fitted plane "
                                                 "from the plane's node on the equator at the March equinox"},
            "sun_max_off_plane_deg": off, "sigma_off_plane_deg": float(np.std(mc[:, 1])),
            "predicted": {"parallax": 0.0, "moving_observer_turning_with_the_sun": -90.0},
            "sun_source": "Astronomical Almanac low-precision formula, equinox of date (cited, ~0.01 deg)",
            "note": "amendment 5f, written after kappa and the plane were known; sign: positive = the sense of the "
                    "Sun's drift among the stars"}


# ---------------------------------------------------------------- the study run

BUSCH_KEW_KAPPA = 20.2527      # Busch 1838, from Kew (comparison only, README 2.6)
BUSCH_COMBINED_KAPPA = 20.1411  # Busch 1838, combined (comparison only)


def run_s3(ctx, P_S2, P_S2_interval):
    """S3 `z11.aberration_loop` (README 4.7 S3, amendment 5d): fetch the two scans' OCR and the third text,
    transcribe Table V, fit."""
    from pathlib import Path
    pages = {}
    for key, ident in IA_COPIES.items():
        p = ctx.http(ia_url(ident), label=f"Busch 1838 scan OCR ({key})", suffix=".xml", max_bytes=DJVU_MAX_BYTES)
        pages[key] = djvu_pages(p)
    dr = Path(ctx.http(DISTANTREADER_URL, label="Busch 1838 OCR text (HathiTrust scan)", suffix=".txt",
                       max_bytes=TEXT_MAX_BYTES)).read_text(encoding="utf-8", errors="replace")
    rows, info = build(pages["uc"], pages["ox"], dr)
    flags = qa(rows)
    out = aberration_loop(rows, info, P_S2, P_S2_interval)
    out.pop("_D", None)
    out.pop("_res", None)
    out["transcription"] = {"n_rows": len(rows), "n_uc": info["n_uc"], "n_ox": info["n_ox"],
                            "sources": dict(Counter(r["src"] for r in rows)),
                            "errata_applied": {" ".join(map(str, k)): v for k, v in info["errata_applied"].items()},
                            "image_checks_used": sum(1 for v in info["used_checks"].values() if v) if hasattr(info["used_checks"], "values")
                            else len(info["used_checks"]), "left_out": info["left_out"],
                            "qa_flags": len(flags), "side_checks": len(S3_SIDE_CHECKS)}
    out["counts_vs_busch"] = {star_name(s): {"ours_incl_left_out": sum(1 for r in rows if r["star"] == s) +
                                             sum(1 for x in info["left_out"] if x["star"] == s),
                                             "busch_m": BUSCH_M[star_name(s)]} for s in range(KEW_STAR + 1)}
    cols = ["star", "site", "page", "date", "division", "seconds", "s1", "dot_step", "s2", "side_from",
            "y_south_arcsec", "t_obs_d_from_1737", "source", "votes"]
    table = {"columns": cols, "rows": [
        [star_name(r["star"]), r["site"], r["page"], r["date"], r["pair"][0] if r.get("pair") else None,
         r["pair"][1] if r.get("pair") else None, r.get("s1"), r.get("k"), r.get("s2"), r.get("side_how"),
         None if r.get("y_south") is None else round(r["y_south"], 3),
         None if r.get("t_obs") is None else round(r["t_obs"], 4), r["src"], r.get("votes")] for r in rows]}
    out["comparison"] = {"busch_kew": BUSCH_KEW_KAPPA, "busch_combined": BUSCH_COMBINED_KAPPA,
                         "note": "known when the pre-registration was written; comparisons, not inputs"}
    return out, table
