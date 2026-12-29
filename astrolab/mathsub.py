"""Subscripts in prose: write a math symbol such as V_x, κ_lo or σ_m as V<sub>x</sub>, so GitHub and the Hugging Face
cards show a subscript instead of a literal underscore (user request 2026-12-29: across the whole project).

Only symbols are changed: a base of one or two letters (Latin or Greek, optionally with ², ³ or ⁰) and a subscript of
one to five letters or digits (or several such parts joined by commas, as in p_T,obs). Left alone are code spans, fenced or indented code, links, URLs, HTML tags, LaTeX,
column names and other identifiers passed in `keep`, any token the same text also writes in backticks (it is an
identifier there), and all-caps keywords with a long subscript (FITS header words such as R_SUN, T_REC).
"""
from __future__ import annotations

import re

_L = r"[A-Za-z\u00c0-\u024f\u0370-\u03ff\u1e00-\u1eff][\u0300-\u036f]?"     # a Latin or Greek letter, maybe with a hat
_S = r"[A-Za-z0-9\u0370-\u03ff]{1,5}"
_TOKEN = re.compile(rf"(?<![\w/.\-\\$&#@\u0300-\u036f])({_L}(?:{_L})?[²³⁰]?)_({_S}(?:,{_S})*)"
                    r"(?![A-Za-z0-9_\u0370-\u03ff\u0300-\u036f]|\.\w)")
_AFTER_SLASH = re.compile(rf"(?:(?<=</sub>/)|(?<=[)²³]/))({_L}(?:{_L})?[²³⁰]?)_({_S}(?:,{_S})*)"
                          r"(?![A-Za-z0-9_\u0370-\u03ff\u0300-\u036f]|\.\w)")
_PROTECT = re.compile(r"`[^`]*`|<[^>\n]+>|\]\([^)\n]*\)|https?://\S+|\$[^$\n]+\$")


# Identifiers that look like symbols but name code, query operations or table columns.
KEEP = {"rs_list", "bp_rp", "is_t3", "is_t10", "is_het", "is_trunc", "at_bound", "dq_out", "AU_km", "n_init"}


def _is_keyword(base: str, sub: str) -> bool:
    return base.isascii() and base.isupper() and sub.isascii() and sub.isupper() and len(sub) >= 3


def backticked(text: str) -> set[str]:
    """Every token written inside backticks somewhere in the text: identifiers, not symbols."""
    out: set[str] = set()
    for code in re.findall(r"`([^`\n]*)`", text):
        out.update(m.group(0) for m in _TOKEN.finditer(code))
    return out


def subscript_line(line: str, keep: set[str]) -> str:
    def fix(segment: str) -> str:
        def rep(m: re.Match) -> str:
            tok, base, sub = m.group(0), m.group(1), m.group(2)
            if tok in keep or _is_keyword(base, sub):
                return tok
            return f"{base}<sub>{sub}</sub>"
        segment = _TOKEN.sub(rep, segment)
        return _AFTER_SLASH.sub(rep, segment)      # a ratio such as g_obs/g_N: the second symbol follows a "/"

    out, pos = [], 0
    for m in _PROTECT.finditer(line):
        out.append(fix(line[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(fix(line[pos:]))
    return "".join(out)


def subscript_markdown(text: str, keep: set[str] | None = None) -> str:
    """Apply subscript_line to the prose of a Markdown document, skipping code blocks and HTML comments."""
    keep = set(keep or ()) | KEEP | backticked(text)
    lines, out, fence, comment = text.split("\n"), [], False, False
    for line in lines:
        s = line.lstrip()
        if s.startswith(("```", "~~~")):
            fence = not fence
            out.append(line)
            continue
        if comment:
            comment = "-->" not in s
            out.append(line)
            continue
        if s.startswith("<!--"):
            comment = "-->" not in s
            out.append(line)
            continue
        if fence or line.startswith(("    ", "\t")) and not re.match(r"\s*([-*+]|\d+[.)])\s", line):
            out.append(line)
            continue
        out.append(subscript_line(line, keep))
    return "\n".join(out)
