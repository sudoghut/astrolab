"""Command line: ``python -m astrolab <command>``. Output is kept short for agents."""
from __future__ import annotations

import argparse
import functools
import http.server
import json
import sys

from . import cache, claims, config, study


def cmd_status(args) -> None:
    studies = study.discover()
    cl = claims.load_all()
    print(f"astrolab @ {config.ROOT}")
    print(f"studies: {len(studies)}")
    for s in studies:
        m = s.meta
        print(f"  {s.id:<48} {m.get('level', '?'):<3} {m.get('status', '?')}")
    print(f"claims: {len(cl)}")
    for c in cl:
        repro = (c.get("reproduction") or {}).get("status", "?")
        print(f"  {c.get('id', c['_file']):<40} {c.get('level', '?'):<3} {c.get('grade', '?'):<12} repro={repro}")
    problems = claims.validate_all()
    if problems:
        print(f"claim/study problems: {sum(map(len, problems.values()))} (run: python -m astrolab claims check)")
    print("cache:", cache.info())


def cmd_new(args) -> None:
    s = study.new(args.slug, args.title, args.level)
    print(f"created {s.path.relative_to(config.ROOT)}")
    print("next: fill title_zh / question_zh in study.yaml and the TODO Chinese title in web/index.html")
    print("      (bilingual rule, AGENTS.md section 2),")
    print("      then README.md (question, hypothesis, criteria) BEFORE writing run.py")
    print("      paper study: follow the paper-study skill (wiki article and argument/ first);")
    print("      otherwise delete argument/ (leave papers: [] and wiki: null in study.yaml)")


def cmd_run(args) -> None:
    study.run(study.resolve(args.study), refresh=args.refresh)


def cmd_explore(args) -> None:
    study.explore(study.resolve(args.study), args.tag, args.set, args.script, refresh=args.refresh)


def cmd_claims(args) -> None:
    if args.action == "check":
        problems = claims.validate_all()
        if not problems:
            print(f"all {len(claims.load_all())} claims valid; all studies have Chinese title/question and valid footprints")
            return
        for f, errs in problems.items():
            for e in errs:
                print(f"{f}: {e}")
        sys.exit(1)
    for c in claims.load_all():
        print(f"{c.get('id'):<40} {c.get('level'):<3} {c.get('grade'):<12} {c.get('title')}")


def cmd_atlas(args) -> None:
    from .results import write_json

    data = claims.atlas_data()
    out = write_json(config.ATLAS / "web" / "data" / "atlas.json", data)
    print(f"wrote {out.relative_to(config.ROOT)}: {len(data['claims'])} claims, {len(data['studies'])} studies")


def cmd_site(args) -> None:
    from pathlib import Path

    from . import site

    dest = Path(args.dest)
    r = site.build(dest)
    bad = site.broken_links(dest)
    print(f"site: {r['files']} files, {r['bytes'] / 1024 ** 2:.2f} MB -> {dest}; skipped {len(r['skipped'])}")
    for s in r["skipped"]:
        print(f"  skipped (type or size): {s}")
    if bad:
        raise SystemExit("broken relative links: " + "; ".join(bad))
    leak = site.sensitive(dest)
    if leak:
        raise SystemExit("local paths or credential-like strings in the site: " + "; ".join(leak))


def cmd_cache(args) -> None:
    if args.action == "prune":
        print(f"removed {cache.prune()} entries")
    elif args.action == "clear":
        print(f"removed {cache.clear()} entries")
    print(json.dumps(cache.info()))


def cmd_serve(args) -> None:
    cmd_atlas(args)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(config.ROOT))
    with http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler) as httpd:
        base = f"http://127.0.0.1:{args.port}"
        print(f"atlas:   {base}/atlas/web/")
        for s in study.discover():
            if (s.path / "web" / "index.html").exists():
                print(f"study:   {base}/studies/{s.id}/web/")
        print("Ctrl+C to stop")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="astrolab", description="Laptop-scale astronomy research environment")
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("status", help="overview of studies, claims, cache").set_defaults(func=cmd_status)

    sp = sub.add_parser("new", help="create a study folder from the template")
    sp.add_argument("slug")
    sp.add_argument("title")
    sp.add_argument("--level", default="L0", choices=study.LEVELS)
    sp.set_defaults(func=cmd_new)

    sp = sub.add_parser("run", help="run a study (name, number, or path)")
    sp.add_argument("study")
    sp.add_argument("--refresh", action="store_true", help="ignore cache and re-fetch")
    sp.set_defaults(func=cmd_run)

    sp = sub.add_parser("explore", help="exploration run: PARAMS overrides or an explore/ script; "
                                         "writes explore/<date>-<tag>/, never results/")
    sp.add_argument("study")
    sp.add_argument("--tag", required=True, help="topic, [a-z0-9-]{1,40}")
    sp.add_argument("--set", action="append", default=[], metavar="KEY=VALUE",
                    help="override a run.py PARAMS entry in memory (repeatable)")
    sp.add_argument("--script", help="run explore/<name>.py (defines main(ctx)) instead of run.py")
    sp.add_argument("--refresh", action="store_true", help="ignore cache and re-fetch")
    sp.set_defaults(func=cmd_explore)

    sp = sub.add_parser("claims", help="list or check claims")
    sp.add_argument("action", nargs="?", default="list", choices=["list", "check"])
    sp.set_defaults(func=cmd_claims)

    sub.add_parser("atlas", help="build atlas/web/data/atlas.json").set_defaults(func=cmd_atlas)

    sp = sub.add_parser("site", help="build the static site for GitHub Pages (Atlas + study pages)")
    sp.add_argument("dest")
    sp.set_defaults(func=cmd_site)

    sp = sub.add_parser("cache", help="cache info / prune / clear")
    sp.add_argument("action", nargs="?", default="info", choices=["info", "prune", "clear"])
    sp.set_defaults(func=cmd_cache)

    sub.add_parser("gaia-login", help="log in to the ESA Gaia archive yourself (credentials are read "
                   "with getpass and never stored; only the session cookie is kept outside the project)"
                   ).set_defaults(func=lambda a: __import__("astrolab.gaia_auth", fromlist=["login"]).login())
    sub.add_parser("gaia-logout", help="end the Gaia archive session and delete the saved cookie"
                   ).set_defaults(func=lambda a: __import__("astrolab.gaia_auth", fromlist=["logout"]).logout())

    sp = sub.add_parser("datasets", help="build a study's open-dataset tables and card (design/033); "
                                          "--wiki rewrites the Wiki Data block, --publish uploads to Hugging Face")
    sp.add_argument("study")
    sp.add_argument("--owner", default=None, help="Hugging Face owner (default: datasets.OWNER)")
    sp.add_argument("--out", help="output folder (default: <cache>/hf/<repo>)")
    sp.add_argument("--wiki", action="store_true", help="write the Data block into the Wiki article")
    sp.add_argument("--publish", action="store_true", help="upload to Hugging Face (needs `hf auth login`)")
    sp.set_defaults(func=lambda a: __import__("astrolab.datasets", fromlist=["main"]).main(a))

    sp = sub.add_parser("serve", help="serve project over http for the web pages")
    sp.add_argument("--port", type=int, default=8765)
    sp.set_defaults(func=cmd_serve)

    args = p.parse_args(argv)
    args.func(args)
