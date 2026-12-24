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
        sel = [r for r in rows if r["star"] in self.stars and r["site"] == "W"]
        self.rows = sel
        self.s = np.array([self.stars.index(r["star"]) for r in sel])
        self.t = np.array([r["t_obs"] for r in sel])
        self.y = np.array([float(r["pair"][0]) * SCALE_W for r in sel])     # southward, arcsec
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
    dof = fit["n"] - len(p0)
    chi2nu = fit["chi2"] / dof
    C *= max(1.0, chi2nu)
    A, B = beta[nm["A"]], beta[nm["B"]]
    kap = math.hypot(A, B)
    g = np.zeros(len(p0))
    g[4 + nm["A"]], g[4 + nm["B"]] = A / kap, B / kap
    sk = math.sqrt(g @ C @ g)
    sP = math.sqrt(C[2, 2])
    return {"kappa": kap, "sigma_kappa": sk, "chi2_nu": chi2nu, "dof": dof, "P_Y": q[2], "sigma_P_Y": sP, "cov": C}
