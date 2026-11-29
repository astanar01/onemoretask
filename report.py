#!/usr/bin/env python3
"""Post a status update from a Claude session onto its task-board card.

    python3 report.py [--board DIR] <task_id> progress "what I'm doing now"
    python3 report.py [--board DIR] <task_id> question "what I need you to decide" [--option "A. ..." --option "B. ..."]
    python3 report.py [--board DIR] <task_id> done "what I did, what is left"
    python3 report.py [--board DIR] <task_id> decision -   < decision.json   (or a JSON string instead of -)

A message of `-` is read from stdin, for every status. `--file <path>` in place of the message reads it
from that file: the form an answer-only card's sandbox lets through when the text holds a backtick, `$(`,
a `<` or a heredoc. Either form leaves the sandbox only as the whole shell command: anything chained to it
(`; echo "exit=$?"`, `&& ...`) runs the lot inside, and the write is refused.

A decision is a choice between options; the card draws all of a task's decisions as one horizontal
tree, each hanging off the option chosen before it, and redraws it as new ones arrive. Its JSON:
{"query": "what was asked", "options": [{"label": "...", "why": "..."}, ...], "chosen": 0, "by": "agent", "why": "..."}
"chosen" is the option's index (null while still open); "by" is "agent" or "you"; 2 to 6 options.
Posting a decision again with the same "query" replaces the earlier one (an open one becomes decided).

    python3 report.py [--board DIR] <task_id> card -   < card.json   (or a JSON string, or --file <path>)

A card suggests a new card for the board: {"title": "...", "notes": "...", "tags": ["..."]} (title required,
at most 8 tags). It shows on this card with an Add it button; the new card lands on the board only when the user
presses it. Agents cannot add cards any other way: the board owns tasks.json.

    python3 report.py [--board DIR] <task_id> plan -   < update.json   (or a JSON string, or --file <path>)

A plan update feeds a plan card's live pane. Send only what changed; a known id or path keeps the fields left out:
{"goal": "...", "phase": "explore|draft|review|ready|tests|code|done",
 "nodes": [{"id": "q1", "parent": "g1", "kind": "goal|question|decision|option|task|risk|note", "label": "...",
            "status": "open|working|decided|done|dropped", "detail": "..."}],
 "files": [{"path": "server.py", "do": "look|change|add", "why": "..."}], "drop": ["node id"], "drop_files": ["path"]}
It does not go in the card's conversation and alerts nobody.

A question can list its choices with `--option "<short label>"` (repeatable, 2 to 6, all different);
the card shows one button per choice that sends it as the answer. Only for `question`.
A button sends only its label, so a label asking for typed text ("type", "write", "tell me", "name it",
"enter", "I will") is refused (exit 2): ask free text as its own question with no --option.
A question with several parts gives each part as `--part "<its question>"` followed by that part's
`--option`s (1 to 8 parts, 2 to 6 options each); the card shows a row of choices per part and one
send button, and the answer arrives as one line per part: "<part> → <option>".

Add `--image <file>` (repeatable) to attach screenshots; they show on the card. An `--image` placed after
a `--part` belongs to that part and shows right under its question; one before the first `--part` shows
under the whole message. `--attach <file>` (repeatable, placed the same way) attaches any other file: a
sound file (.wav, .mp3, .ogg, .flac, .m4a, .aac, .opus) gets a player on the card. A file placed in one part
but named like a choice of exactly one other part (depart_1.wav, choice "depart_1") moves to that part.
--board is the project's board folder; without it, the board of the git repo
containing the current directory.

Works whether or not server.py is running: it appends to
<board>/agent_reports/<task_id>.json, which the board reads. After `question`,
end your turn; the answer arrives as your next message.

A report plainly written in another language than the user's latest message on
the card is refused. When the user asked for that language, pass
`--lang <language>` to post it anyway.
"""
import json
import os
import re
import shlex
import sys

import reports

STATUSES = ("progress", "question", "done")
TYPED_TEXT = re.compile(r"\b(type|write|tell me|name it|enter|I will)\b", re.I)
LABEL_MARK = re.compile(r"^\s*[A-Za-z0-9]{1,2}[.)]\s+")  # "A. " / "a) " / "1. " before a choice's name

args, files, board, lang, options, parts, msg_file = [], [], None, None, [], [], None
it = iter(sys.argv[1:])
for a in it:
    if a in ("--image", "--attach"):
        f = next(it, None) or sys.exit(f"{a} needs a file")
        (parts[-1]["files"] if parts else files).append((f, a == "--attach"))
    elif a == "--option":
        o = next(it, None)
        (parts[-1]["options"] if parts else options).append(o if o is not None else sys.exit("--option needs a label"))
    elif a == "--part":
        q = next(it, None)
        parts.append({"q": q if q is not None else sys.exit("--part needs its question"), "options": [], "files": []})
    elif a == "--board":
        board = next(it, None) or sys.exit("--board needs a folder")
    elif a == "--lang":
        lang = next(it, None) or sys.exit("--lang needs a language")
    elif a == "--file":
        msg_file = next(it, None) or sys.exit("--file needs a file")
    else:
        args.append(a)
if len(args) != (2 if msg_file else 3) or args[1] not in STATUSES + ("decision", "plan", "card"):
    sys.exit(__doc__)
if msg_file:
    try:
        with open(msg_file, encoding="utf-8") as f:
            args.append(f.read())
    except (OSError, UnicodeDecodeError) as e:
        sys.exit(f"--file {msg_file}: {e}")
task_id, status, message = args
asked = status
if message == "-" and not msg_file:
    message = sys.stdin.read()
try:
    reports._path("", task_id)
except ValueError as e:
    sys.exit(str(e))
if status not in ("decision", "plan", "card") and not message.strip():
    sys.exit(f"{status} needs a message")
if options:
    if status != "question":
        sys.exit("--option only goes with question")
    try:
        options = reports.check_options(options)
    except ValueError as e:
        sys.exit(f"question: {e}")
if parts:
    if status != "question":
        sys.exit("--part only goes with question")
    if options:
        sys.exit("question: put every --option after its --part")
    part_files = [p.pop("files") for p in parts]
    try:
        parts = reports.check_parts(parts)
    except ValueError as e:
        sys.exit(f"question: {e}")
typed = next((o for o in options + [o for p in parts for o in p["options"]] if TYPED_TEXT.search(o)), None)
if typed:
    # A button sends only its label, so "C. Other (I will type it)" came back with nothing typed.
    print(f'question: option "{typed}" asks for typed text, but a button sends only its label. Ask free text '
          "as its own question with no --option.", file=sys.stderr)
    sys.exit(2)
decision = None
if status == "decision":
    try:
        decision = reports.check_decision(json.loads(message))
    except (ValueError, TypeError) as e:
        sys.exit(f"decision: {e}")
    message, status = reports.decision_message(decision), "progress"
card, card_text = None, None
if status == "card":
    try:
        card = reports.check_card(json.loads(message))
    except (ValueError, TypeError) as e:
        sys.exit(f"card: {e}")
    message, status, card_text = reports.card_message(card), "progress", card["title"] + "\n\n" + card["notes"]
board = board or reports.board_dir(reports.project_root())
if status == "plan":
    try:
        plan = reports.update_plan(board, task_id, json.loads(message))
    except (ValueError, TypeError) as e:
        sys.exit(f"plan: {e}")
    except PermissionError as e:
        sys.exit(f"Not posted: the board refused the write ({e}). Run this report command alone, nothing chained to "
                 "it, and pass the update with --file <a file outside the project>.")
    print(f"plan of task {task_id}: {len(plan['nodes'])} nodes, {len(plan['files'])} files")
    sys.exit(0)
mismatch = None if lang else reports.language_mismatch(board, task_id, card_text or message)
if mismatch:
    sys.exit(f"Not posted: this report is in {mismatch[0]}, but the user's latest message on the card is in "
             f"{mismatch[1]}. Write it again in {mismatch[1]}. A task ABOUT {mismatch[0]} is not a request to "
             f"answer in it. Only if the user asked for {mismatch[0]} answers, add --lang {mismatch[0]}.")


def refused(e):
    """The board folder is read-only for this shell: Claude Code's sandbox kept the command inside it (see
    --file above), so say how to post the same text instead of a traceback."""
    # Keep every other flag in its order (a --part's --option and --image follow it), so the retry still carries
    # the pictures, sound files and choices; only the message moves to --file.
    keep, rest = [], iter(sys.argv[1:])
    for a in rest:
        if a in ("--image", "--attach", "--option", "--part", "--lang", "--board", "--file"):
            v = next(rest, "")
            if a not in ("--board", "--file"):
                keep += [a, os.path.abspath(v) if a in ("--image", "--attach") else v]
    retry = " ".join(shlex.quote(a) for a in ("python3", os.path.abspath(__file__), "--board", board, task_id, asked, *keep))
    sys.exit(f"Not posted: the board refused the write ({e}). This shell runs in a sandbox where the project is "
             "read-only. The report command only runs outside it when it is the whole shell command (nothing "
             "chained before or after it: no `;`, `&&`, `||` or `|`, not even `echo $?`) and its text has no "
             "backtick, no `$(`, no `<` and no heredoc. Write the message to a file outside the project with the "
             f"Write tool, then post it with exactly this, alone: {retry} --file <that file>")


def store(paths):
    names = []
    for p, any_file in paths:
        try:
            with open(p, "rb") as f:
                data = f.read()
        except OSError as e:
            sys.exit(f"{p}: {e}")
        try:
            folder = reports.log_images(board)
            name = reports.store_file(data, folder, os.path.basename(p)) if any_file else reports.store_image(data, folder)
        except PermissionError as e:
            refused(e)
        except (OSError, ValueError) as e:
            sys.exit(f"{p}: {e}")
        if name not in names:
            names.append(name)
    return names


def owner(path):
    """The one part with a choice named like this file (depart_1.wav -> "depart_1"), else None."""
    stem = os.path.splitext(os.path.basename(path))[0].strip().lower()
    hits = {i for i, p in enumerate(parts) for o in p["options"] if LABEL_MARK.sub("", o).strip().lower() == stem}
    return hits.pop() if len(hits) == 1 else None

moved = []
if parts:
    # Ten sounds put after the last part all showed under it, none under part 1 whose choices they were.
    placed = [[] for _ in parts]
    for i, paths in enumerate(part_files):
        for f in paths:
            j = owner(f[0])
            placed[i if j is None else j].append(f)
            if j is not None and j != i:
                moved.append(f"{os.path.basename(f[0])} -> part {j + 1}")
    part_files = placed

images = store(files)
for p, paths in zip(parts, part_files if parts else []):
    if paths:
        p["images"] = store(paths)  # shown under that part's question, not at the end of the message
n_images = len(images) + sum(len(p.get("images", [])) for p in parts)
try:
    reports.append(board, task_id, status, message.strip(), "claude", images=images, decision=decision,
                   options=options, parts=parts, card=card)
except PermissionError as e:
    refused(e)
print(f"reported {'decision' if decision else 'card' if card else status} on task {task_id}" + (f" with {n_images} image(s)" if n_images else ""))
if moved:
    print("moved to the part with a choice of the same name: " + ", ".join(moved))
