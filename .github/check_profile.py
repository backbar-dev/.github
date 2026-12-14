"""Check the committed profile against the reviewed directory. No network access."""

import json
import re
import subprocess
import sys
from pathlib import Path

# Change the destinations only after verifying the replacement public sources.
STARTERS = {
    "Gas": "uppertoe/vps-app-template",
    "Block": "uppertoe/vps-static-site-template",
    "Circuit": "uppertoe/vps-app-kit",
}
GROUPS = {
    "Core": {"Label": "label", "Interlock": "interlock"},
    "Demos": {"South Bay": "southbay-site"},
    "Engineering": {"Theatre List": "theatre-list", "Build Journal": "build-journal"},
    "Operations": {"Monitor": "monitor", "Monitor Collector": "monitor-collector", "Uptime": "uptime"},
    "Website": {"Backbar website": "website"},
}
DEMO = ("[South Bay](https://github.com/backbar-dev/southbay-site) is a sailing club website. "
        "Bookings is in development and unavailable for use.")
LINK = re.compile(r"\[([A-Za-z ]+)\]\(https://github\.com/([a-z-]+/[a-z-]+)\)")


def directory(text):
    """Accept only the profile's plain paragraphs and two-column table."""
    parts = text.rstrip("\n").split("\n\n")
    if len(parts) != 6 or parts[::2] != ["# Backbar", "## Build an application", "## Explore the projects"]:
        raise ValueError("Check the profile sections")
    table = parts[5].splitlines()
    if table[:2] != ["| Area | Repositories |", "| --- | --- |"] or len(table) != len(GROUPS) + 2:
        raise ValueError("Check the project table")
    targets = set()
    bodies = [parts[1], parts[3]]
    for area, row in zip(GROUPS, table[2:]):
        prefix = f"| {area} | "
        if not row.startswith(prefix) or not row.endswith(" |"):
            raise ValueError(f"Check the {area} row")
        body = row[len(prefix):-2]
        if area == "Demos" and body != DEMO:
            raise ValueError("Check availability and omit the withdrawn invitation")
        bodies.append(body)
    expected = [{}, STARTERS] + [
        {label: "backbar-dev/" + repo for label, repo in group.items()} for group in GROUPS.values()
    ]
    for body, links in zip(bodies, expected):
        if LINK.findall(body) != list(links.items()):
            raise ValueError(f"Check repository names and destinations for {list(links)}")
        prose = LINK.sub("Link", body)
        if not re.fullmatch(r"[A-Z][a-zA-Z ,.'-]*", prose):
            raise ValueError("Use plain profile prose")
        if body != DEMO and re.search(r"\b(bookings?|planner|inbox)\b", prose, re.I):
            raise ValueError("Keep Bookings in the availability statement")
        targets.update(links.values())
    return targets


def public_sources(targets, rows):
    """Optional separate readback of [repository, visibility, archived, branch] rows."""
    for target in targets:
        matches = [row for row in rows if row[0] == target]
        if len(matches) != 1 or matches[0][1:] != ["public", False, "main"] or matches[0][2] is not False:
            raise ValueError(f"Missing or inconsistent public source evidence for {target}")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("Usage: check_profile.py [repository-readback.json]")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    data = subprocess.check_output(["git", "show", revision + ":profile/README.md"])
    targets = directory(data.decode())
    print(f"{revision} matches the directory of {len(targets)} reviewed destinations")
    if len(sys.argv) == 2:
        public_sources(targets, json.loads(Path(sys.argv[1]).read_text()))
        print("Matched provided public repository observations")
