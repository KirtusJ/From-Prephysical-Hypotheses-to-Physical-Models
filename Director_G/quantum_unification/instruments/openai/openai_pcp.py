"""OpenAI for the Windows parent and the PCP-OS Ethernet guest. Offline unless --live."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from shared import Failure, need, bridge
import source
import responses as api


def dispatch(prompt, route, model, effort, tokens, paid, work, held):
    need(route in ("parent", "guest"), "Unexpected route.")
    prompt = api.plain(prompt, api.MAX_INPUT)
    api.options(model, effort, tokens)
    if paid:
        source.get()  # fail locally before starting a VM

    used = False
    def handle(q):
        nonlocal used
        need(not used and q == prompt, "One exact question required.")
        used = True
        if not paid:
            return "Offline echo • " + q, {"source": route, "model_calls": 0}
        pair = api.live(q, route, model, effort, tokens)
        held.append(pair[0])
        return pair
    if route == "parent":
        return handle(prompt)
    result, meta = bridge.run(work, prompt, handle)
    need(used and meta.get("ethernet", {}).get("readback") is True,
         "Missing Ethernet receipt.")
    need(result == (held[0] if paid else "Offline echo • " + prompt),
         "Returned text differs from parent data.")
    return result, meta


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(required=True, dest="action")
    sub.add_parser("link", help="remember a local path only").add_argument("--env-file", required=True, type=Path)
    sub.add_parser("status")
    sub.add_parser("usage")
    sub.add_parser("models", help="authenticated model listing")
    for route in ("parent", "guest"):
        p = sub.add_parser(route)
        p.add_argument("--input", type=Path, help="UTF-8 text. Otherwise standard input.")
        p.add_argument("--output", type=Path, help="new file only")
        p.add_argument("--work", type=Path, default=ROOT.parent)
        p.add_argument("--live", action="store_true", help="one paid request")
        p.add_argument("--model", choices=list(api.RATES), default=api.DEFAULT)
        p.add_argument("--effort", choices=api.LEVELS, default="low")
        p.add_argument("--tokens", type=int, default=2048, help="128 to 8192, including reasoning")
    args = cli.parse_args()
    if args.action == "link":
        source.link(args.env_file)
        return print("Saved a reference to the existing environment file.")
    if args.action == "status":
        source.get()
        return print("OpenAI credential available locally. No request sent.")
    if args.action == "usage":
        return print(json.dumps(api.tally(), indent=2))
    if args.action == "models":
        models = api.catalog()
        need(models, "No supported models listed.")
        return print("\n".join(models))
    if args.input:
        with args.input.open("rb") as f:
            data = f.read(api.MAX_INPUT+1)
    elif sys.stdin.isatty():
        data = input("Question > ").encode("utf8")
    else:
        data = sys.stdin.buffer.read(api.MAX_INPUT+1)
    need(len(data) <= api.MAX_INPUT, "Input file exceeds the byte limit.")
    prompt = data.decode("utf-8-sig")
    if args.output:
        backup = args.output.with_name(args.output.name + ".unverified")
        need(args.output.parent.is_dir() and not args.output.exists() and not backup.exists(),
             "Select an unused output path in an existing directory.")
    held = []
    try:
        answer, receipt = dispatch(prompt, args.action, args.model, args.effort, args.tokens,
                                   args.live, args.work, held)
    except Exception:
        if held and args.output:
            with backup.open("x", encoding="utf8", newline="") as f:
                f.write(held[0])
            print("Saved provider answer with .unverified suffix. Guest check failed.", file=sys.stderr)
        raise
    print(json.dumps(receipt, sort_keys=True), file=sys.stderr)
    if args.output:
        with args.output.open("x", encoding="utf8", newline="") as f:
            f.write(answer)
    else:
        print(answer)


if __name__ == "__main__":
    try:
        main()
    except Failure as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
    except KeyboardInterrupt:
        print("Cancelled.", file=sys.stderr)
        sys.exit(130)
    except Exception as exc:
        print("Stopped (" + type(exc).__name__ + "). No automatic retry.", file=sys.stderr)
        sys.exit(1)
