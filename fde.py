"""Study log.

uv run python fde.py log 60 --done "fizzbuzz, grade" --stuck "slicing"
uv run python fde.py summary
"""

import argparse
import re
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEEK_1 = date(2026, 12, 28)
TARGET_HOURS = 10


def current_week(today: date) -> int:
    """Calendar week of the plan. Setup days before Week 1 count as Week 1."""
    return max(1, (today - WEEK_1).days // 7 + 1)


def add_entry(root: Path, week: int, today: date, minutes: int, done: str, stuck: str) -> Path:
    path = root / "log" / f"week-{week:02d}.md"
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        path.write_text(f"# Week {week} log\n\n", encoding="utf-8")
    entry = f"- {today} | {minutes} min | done: {' '.join(done.split())}"
    if stuck:
        entry += f" | stuck: {' '.join(stuck.split())}"
    with path.open("a", encoding="utf-8") as file:
        file.write(entry + "\n")
    return path


def hours_by_week(root: Path) -> dict[int, float]:
    hours = {}
    for path in sorted((root / "log").glob("week-*.md")):
        minutes = re.findall(r"^- \S+ \| (\d+) min", path.read_text(encoding="utf-8"), re.M)
        hours[int(path.stem.removeprefix("week-"))] = sum(map(int, minutes)) / 60
    return hours


def commit(root: Path, message: str) -> None:
    """Commit the log and exercises only, whatever else is changed or staged."""
    paths = [name for name in ("log", "exercises") if (root / name).exists()]
    subprocess.run(["git", "-c", "core.safecrlf=false", "add", "--", *paths], cwd=root, check=True)
    subprocess.run(["git", "-c", "core.safecrlf=false", "commit", "-q", "-m", message, "--", *paths], cwd=root, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="FDE study log")
    commands = parser.add_subparsers(dest="command", required=True)
    log = commands.add_parser("log", help="log a session and commit it")
    log.add_argument("minutes", type=int)
    log.add_argument("--done", required=True)
    log.add_argument("--stuck", default="")
    log.add_argument("--week", type=int, help="default: this calendar week")
    commands.add_parser("summary", help="hours per week")
    args = parser.parse_args()

    if args.command == "log":
        if not 1 <= args.minutes <= 960:
            parser.error("minutes must be between 1 and 960")
        week = args.week or current_week(date.today())
        path = add_entry(ROOT, week, date.today(), args.minutes, args.done, args.stuck)
        commit(ROOT, f"Week {week}: {args.done}")
        print(f"Logged {args.minutes} min in {path.relative_to(ROOT)} and committed. Next: git push")
    else:
        for week, hours in hours_by_week(ROOT).items():
            print(f"Week {week:2d}: {hours:4.1f} of {TARGET_HOURS} hours")


if __name__ == "__main__":
    main()
