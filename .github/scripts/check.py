"""Checks the header of every SKILL.md, the plugin files and all links. Needs only the Python standard library."""

import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
UTM = "utm_source=github&utm_medium=repo&utm_campaign=market-research-skills"
KEY = re.compile(r"X-API-KEY: (?!\$SCRAPPA_API_KEY)|SCRAPPA_API_KEY=\"?(?!YOUR_API_KEY)[^\s\"$]", re.IGNORECASE)
TOKEN = re.compile(r"\b(?=[A-Za-z0-9_|]*[0-9])(?=[A-Za-z0-9_|]*[A-Za-z])[A-Za-z0-9_|]{32,}\b")
errors = []


def check_headers():
    files = sorted(ROOT.glob("skills/*/SKILL.md"))
    if len(files) != len(list(ROOT.glob("skills/*"))):
        errors.append("a folder in skills/ has no SKILL.md")
    rules = set()
    for file in files:
        name = file.parent.name
        text = file.read_text(encoding="utf-8")
        header = re.match(r"---\nname: ([a-z0-9-]{1,64})\ndescription: (\".*\")\nlicense: MIT\n---\n", text)
        if not header:
            errors.append(f"{name}: the header needs name, description in quotes and license")
            continue
        if header[1] != name:
            errors.append(f"{name}: name in the header is {header[1]}")
        if not 50 <= len(json.loads(header[2])) <= 1024:
            errors.append(f"{name}: description needs 50 to 1024 characters")
        rules.add(text.partition("\n## Rules\n")[2])
        if f"skills/{name})" not in (ROOT / "README.md").read_text(encoding="utf-8"):
            errors.append(f"{name}: missing in README.md")
    if len(rules) != 1 or "" in rules:
        errors.append("the section Rules is missing or differs between the skills")


def check_keys():
    for file in sorted(ROOT.rglob("*")):
        if not file.is_file() or ".git" in file.relative_to(ROOT).parts or file == pathlib.Path(__file__).resolve():
            continue
        text = file.read_text(encoding="utf-8")
        if KEY.search(text) or TOKEN.search(re.sub(r"https?://\S+", "", text)):
            errors.append(f"{file.relative_to(ROOT)}: looks like a real API key")


def check_links(files):
    urls = set()
    for file in files:
        text = file.read_text(encoding="utf-8")
        for target in re.findall(r"\]\((?!https?://|#)([^)\s]+)\)", text):
            if not (file.parent / target).exists():
                errors.append(f"{file.relative_to(ROOT)}: {target} does not exist")
        prose = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        urls.update(url.rstrip(".,") for url in re.findall(r"https://[^\s)\"'`<>|]+", prose) if "AD_ARCHIVE_ID" not in url)
    for url in sorted(urls):
        if url.startswith("https://scrappa.co/register") and UTM not in url:
            errors.append(f"{url}: utm parameters are missing")
        if url in ("https://scrappa.co/api", "https://scrappa.co/mcp"):
            continue  # they answer only to requests with a key
        if not url.startswith(("https://scrappa.co", "https://github.com/Scrappa-co")):
            continue  # sources in the examples, they belong to others
        status = fetch(url)
        print(status, url)
        if status != 200:
            errors.append(f"{url}: answered {status}")


def fetch(url):
    status = None
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "market-research-skills link check"})
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.status
        except urllib.error.HTTPError as error:
            status = error.code
        except OSError as error:
            status = str(error)
        time.sleep(3 * (attempt + 1))
    return status


for manifest in ("plugin.json", "marketplace.json"):
    json.loads((ROOT / ".claude-plugin" / manifest).read_text(encoding="utf-8"))
check_headers()
check_keys()
check_links(sorted(ROOT.glob("*.md")) + sorted(ROOT.glob("skills/*/*.md")) + sorted(ROOT.glob("examples/*.md")))
print("\n".join(errors) or "All checks passed")
sys.exit(1 if errors else 0)
