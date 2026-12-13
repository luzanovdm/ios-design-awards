"""Check an independent design inventory against a manual review. No image scoring."""
import argparse
import html
import json
import os
import struct
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import quote

LABEL = dict(match="Matched", code="Screenshot needed", diff="Mismatch",
             decision="Decision needed", exception="Exception", open="Unverified")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate key {key}")
        result[key] = value
    return result


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def esc(value):
    return html.escape(str(value), quote=True)


def link(path, out):
    return esc(quote(os.path.relpath(path, out.parent), safe="/."))


def existing(base, value):
    if not value:
        return None
    require(isinstance(value, str) and not Path(value).is_absolute(),
            f"Expected a relative path, got {value!r}")
    path = (base / value).resolve()
    return path if path.is_file() and path.stat().st_size else None


def png(path):
    if not path:
        return None
    with path.open("rb") as stream:
        data = stream.read(24)
        if len(data) != 24 or data[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR":
            return None
        stream.seek(-12, 2)
        if stream.read(12) != b"\x00\x00\x00\x00IEND\xaeB\x60\x82":
            return None
    size = struct.unpack(">II", data[16:])
    return size if min(size) else None


def frame(title, path, size, out, overlay=None):
    if not size:
        return f"<figure><figcaption>{title}</figcaption>Missing PNG</figure>"
    url = link(path, out)
    layer = (f'<img class="overlay" loading="lazy" src="{link(overlay, out)}" alt="">' if overlay else "")
    return (f'<figure><figcaption>{title} · {size[0]} × {size[1]}</figcaption>'
            f'<a href="{url}"><img loading="lazy" src="{url}" alt="{title}">{layer}</a></figure>')


def render(args):
    scope, review = read(args.scope), read(args.review)
    require(isinstance(scope, list) and scope and isinstance(review, dict),
            "Expected a nonempty array of targets and an object of review results")
    require(args.build.strip(), "Missing build ID")
    ids, originals, seen_frames = set(), set(), Counter()
    for state in scope:
        key = state["id"]
        require(isinstance(key, str) and key.strip() and key not in ids, f"Invalid or duplicate ID {key}")
        ids.add(key)
        originals.update(existing(args.scope.parent, state.get(k)) for k in ("before", "target"))
        require(isinstance(state["checks"], dict) and state["checks"], f"{key} has no checks")
        actual = existing(args.review.parent, review.get(key, {}).get("actual"))
        if actual:
            seen_frames[actual] += 1
    require(not (review.keys() - ids), f"Unknown IDs {sorted(review.keys() - ids)}")
    cards, states, decisions = [], Counter(), Counter()
    for state in scope:
        key = state["id"]
        result = review.get(key, {})
        answers = result.get("checks", {})
        require(isinstance(answers, dict) and not (answers.keys() - state["checks"].keys()),
                f"{key} contains unknown checks")
        before, target = [existing(args.scope.parent, state.get(k)) for k in ("before", "target")]
        actual = existing(args.review.parent, result.get("actual"))
        bs, ts, ac = map(png, (before, target, actual))
        issues = []
        if not ts:
            issues.append("Missing target PNG")
        if not ac:
            issues.append("Missing app screenshot")
        if result and result.get("build") != args.build:
            issues.append("Build ID differs or is missing")
        if actual and (actual in originals or seen_frames[actual] > 1):
            issues.append("Reused screenshot file")
        comparable = ts and ac and abs(ts[0] * ac[1] - ac[0] * ts[1]) <= max(ac[0], ts[0])
        if ts and ac and not comparable:
            issues.append("Image aspect ratios differ")
        rows, flags = [], set()
        for cid, spec in state["checks"].items():
            title = spec if isinstance(spec, str) else spec["text"]
            require(isinstance(title, str) and title.strip(), f"{key}/{cid} has no description")
            item = answers.get(cid, {})
            status = item.get("status", "open")
            require(status in LABEL, f"{key}/{cid} has unknown status {status}")
            proof = existing(args.review.parent, item.get("proof"))
            note = item.get("note", "").strip()
            missing = []
            if status in ("match", "exception"):
                if not note:
                    missing.append("missing observation")
                if (isinstance(spec, dict) and spec.get("evidence") or item.get("proof")) and not proof:
                    missing.append("missing evidence")
                if issues or missing:
                    status = "open"
            proof_link = f'<a href="{link(proof,args.out)}">Evidence</a>' if proof else ""
            flags.add(status)
            decisions[status] += 1
            rows.append(f'<li><b>{LABEL[status]}</b> · {esc(cid)} · {esc(title)}'
                        f'<div>{esc(note)} {", ".join(missing)} {proof_link}</div></li>')
        category = "match" if flags == {"match"} else (
            "exception" if flags <= {"match", "exception"} else "open")
        states[category] += 1
        images = (frame("Before", before, bs, args.out) + frame("Target", target, ts, args.out, actual if comparable else None)
                  + frame("App", actual, ac, args.out))
        control = ""
        if comparable:
            control = ('<label>Overlay app screenshot on target '
                       '<input type="range" min="0" max="100" value="0" '
                       'oninput="this.closest(\'article\').style.setProperty(\'--alpha\',this.value/100)"></label>')
        cards.append(f'<article class="{category}"><h2>{esc(key)} · {esc(state["name"])}</h2>'
                     f'<p>Build {esc(result.get("build", "—"))} · {" · ".join(issues)}</p>'
                     f'{control}<section>{images}</section><ul>{"".join(rows)}</ul></article>')
    summary = (f'States matched {states["match"]}/{len(scope)}, '
               f'exceptions {states["exception"]}, open {states["open"]}. '
               f'Checks matched {decisions["match"]}/{sum(decisions.values())}.')
    page = PAGE.replace("@summary@", esc(summary)).replace("@build@", esc(args.build))
    require(args.out.suffix.lower() == ".html" and not args.out.is_symlink(), "Choose an .html file that is not a symbolic link")
    if args.out.exists():
        with args.out.open("rb") as current:
            require(current.read(64).startswith(b"<!doctype html><!-- ios-design-awards -->"),
                    "Choose another file name. This file was created outside review.py")
    args.out.write_text(page + "".join(cards) + "</main></html>", encoding="utf-8")
    print(summary)
    return int(states["match"] != len(scope))


PAGE = """<!doctype html><!-- ios-design-awards -->
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Visual review</title>
<style>
body{font:16px/1.5 system-ui;color:#192035;background:#f3f5fa;margin:2vw}
header,main{max-width:1350px;margin:auto}article{background:white;border-radius:18px;padding:2vw;margin:20px 0}
section{display:grid;grid-template-columns:repeat(3,minmax(230px,1fr));gap:1vw;overflow:auto;align-items:start}
figure{margin:0;position:relative}img{width:100%;display:block}figcaption{padding:10px 0;font-size:14px;white-space:nowrap}
figure a{position:relative;display:block}
li{margin:.65em 0}li div{color:#48546c}input{vertical-align:middle}
body:has(#hide:checked) .match{display:none}article:not(.match) h2{color:#93421b}
.overlay{position:absolute;inset:0;opacity:var(--alpha,0);pointer-events:none}
</style>
<header><h1>Visual review · @build@</h1><p>@summary@</p>
<p>Results reflect the reviewer's findings. Select an image to view it at full size.</p>
<label><input id="hide" type="checkbox"> Hide matching states</label></header>
<main>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", type=Path)
    parser.add_argument("review", type=Path)
    parser.add_argument("--build", required=True)
    parser.add_argument("--out", type=Path, required=True)
    try:
        return render(parser.parse_args())
    except (ValueError, KeyError, AttributeError, TypeError, OSError) as err:
        print(f"Invalid data — {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
