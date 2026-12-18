import json
import sys

from . import __version__
from .core import demo_request, plan_cake
from .grafico import grafico_svg


def print_result(res):
    print("%d layers · %.0f cm pan · %s frosting · %d servings · height %.1f cm"
          % (res["layer_count"], res["diameter_cm"], res["frosting"],
             res["servings"], res["total_height_cm"]))
    for row in res["rows"]:
        print("%-28s %-14s %s" % (row["label"], row["value"], row["note"]))
    print("schedule %d min (decorating %d min)" % (res["schedule_min"], res["decorating_min"]))
    for warning in res["warnings"]:
        print("! " + warning)


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1930 " + __version__)
        elif cmd == "demo":
            print("ARA 1930 — Cake Decorating Notebook (demo, 2026-12-18)")
            print_result(plan_cake(demo_request()))
        elif cmd == "cake":
            if len(args) < 2:
                print("usage: ara1930 cake exemplo/bolo.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                print_result(plan_cake(json.load(fh)))
        elif cmd == "grafico":
            svg = grafico_svg(plan_cake(demo_request()))
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(svg)
                print("grafico written to " + args[1])
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import serve
            serve()
        else:
            print("usage: ara1930 [demo|cake <file>|grafico [path]|serve|--version]", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
