#!/usr/bin/env python3
"""
Actualiza la sección "now building" del README con los últimos repos
públicos que tocó 4l3j0Ok, usando la API pública de GitHub
(api.github.com/users/4l3j0Ok/repos).

Pensado para correr desde GitHub Actions (ver
.github/workflows/update-recent-repos.yml), pero también se puede
correr a mano:

    python3 scripts/update-recent-repos.py
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

USERNAME = "4l3j0Ok"
SELF_REPO = "4l3j0Ok"  # este mismo repo de perfil: nunca listarlo
COUNT = 4
README = Path(__file__).resolve().parent.parent / "README.md"
START = "<!-- RECENT-REPOS:START -->"
END = "<!-- RECENT-REPOS:END -->"


def fetch_repos():
    url = f"https://api.github.com/users/{USERNAME}/repos?sort=pushed&per_page=30"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-readme-bot",
    }
    # Sin token el límite es por IP, y los runners de Actions comparten IPs.
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.load(resp)


def pick_recent(repos):
    picked = []
    for r in repos:
        if r.get("fork") or r.get("archived"):
            continue
        if r["name"] == SELF_REPO:
            continue
        picked.append(r)
        if len(picked) == COUNT:
            break
    return picked


def build_block(repos):
    links = " ·\n    ".join(
        f'<a href="{r["html_url"]}">{r["name"]}</a>' for r in repos
    )
    return (
        f"{START}\n"
        '<p align="center">\n'
        "  <samp>\n"
        "    now building ·\n"
        f"    {links}\n"
        "  </samp>\n"
        "</p>\n"
        f"{END}"
    )


def main():
    repos = pick_recent(fetch_repos())
    if not repos:
        print("No se encontraron repos para listar, no se modifica el README.")
        return 0

    block = build_block(repos)
    content = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)

    if not pattern.search(content):
        print("No se encontraron los marcadores RECENT-REPOS en el README.", file=sys.stderr)
        return 1

    new_content = pattern.sub(lambda _: block, content)
    if new_content == content:
        print("Sin cambios: ya estaba actualizado.")
        return 0

    README.write_text(new_content, encoding="utf-8")
    print("README actualizado con los repos:", ", ".join(r["name"] for r in repos))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
