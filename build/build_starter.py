#!/usr/bin/env python3
"""
Build the AI Chief of Staff STARTER edition from src/starter/.

One source, every platform, every client:
  - platforms: claude (a plugin) and chatgpt (a project: instructions + prompt files)
  - editions:  "generic", plus one per client config folder listed in
               build/clients.local.json

CLIENT MATERIAL NEVER LIVES IN THIS REPO. This repo is public. A client's
config folder sits in that client's own private folder, and
build/clients.local.json (git-ignored) lists where those folders are:

  {"clients": ["/path/to/Client Work/<Client>/AI Chief of Staff/client-config"]}

A client config folder holds:
  client.json      {"id", "name", "platforms": [...], "out": "../build"}
  rules.md         injected as {{CLIENT_RULES}} into the operating manual
  rules-short.md   injected as {{CLIENT_RULES_SHORT}} into the scheduled digest
  hooks/<name>.md  replaces the default text of the hook with that name
  "variant"        optional in client.json: "personal" builds from the personal variant

Variants: src/starter/personal/ holds the personal edition (personal email,
household profile, life-admin jobs). Its skills/ folder is a complete set of its
own. Its templates/, docs/ and partials/ override the base file of the same
name; anything it does not have comes from the base source.

Source markup:
  {{#claude}}...{{/claude}}            kept on Claude only
  {{#chatgpt}}...{{/chatgpt}}          kept on ChatGPT only
  {{#hook name}}default{{/hook}}       the default, unless the client has hooks/name.md
  {{> name}}                            the partial in src/starter/partials/name.md
  {{MANUAL}} {{AI}} {{VERSION}} {{FOLDER_NAME}} {{CLIENT_RULES}} {{CLIENT_RULES_SHORT}}

Output: generic to dist/starter/generic/<platform>/, personal to
dist/starter/personal/claude/; each client to its own
"out" folder (outside this repo). One zip per platform.
This script does not touch the full edition's build (build/build.py) or its outputs.

Run:  python3 build/build_starter.py
"""

from __future__ import annotations

import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "starter"
OUT = ROOT / "dist" / "starter"
CLIENTS_LIST = ROOT / "build" / "clients.local.json"

PLATFORMS = ("claude", "chatgpt")
MANUAL_NAME = {"claude": "CLAUDE.md", "chatgpt": "PROJECT-INSTRUCTIONS.md"}
AI_NAME = {"claude": "Claude", "chatgpt": "ChatGPT"}
FOLDER_NAME = {"claude": "this folder", "chatgpt": "the profile files or any output"}
PROFILE_FILES = ["about-me.md", "my-voice.md", "connections.md"]
MAX_DESCRIPTION = 1024
CHATGPT_INSTRUCTIONS_LIMIT = 8000  # project instructions box; warn above this
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # stable zips: no timestamp churn

# A block whose markers sit on their own lines: the marker lines go too, so a
# kept block leaves no blank line behind and a dropped one leaves nothing.
LINE_BLOCK_RE = re.compile(r"^\{\{#([a-z0-9-]+)\}\}\n(.*?)^\{\{/\1\}\}\n", re.DOTALL | re.MULTILINE)
# A block inside a line, such as a skill description.
BLOCK_RE = re.compile(r"\{\{#([a-z0-9-]+)\}\}(.*?)\{\{/\1\}\}", re.DOTALL)
PARTIAL_RE = re.compile(r"\{\{> ([a-z0-9-]+)\}\}")
LINE_HOOK_RE = re.compile(r"^\{\{#hook ([a-z0-9-]+)\}\}\n(.*?)^\{\{/hook\}\}\n", re.DOTALL | re.MULTILINE)
HOOK_RE = re.compile(r"\{\{#hook ([a-z0-9-]+)\}\}(.*?)\{\{/hook\}\}", re.DOTALL)
hooks_seen: set[str] = set()
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.DOTALL)

errors: list[str] = []


def fail(message: str) -> None:
    print(f"BUILD FAILED: {message}", file=sys.stderr)
    raise SystemExit(1)


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


# ----------------------------------------------------------------------------
# editions and rendering
# ----------------------------------------------------------------------------


VARIANTS = ("personal",)
DISPLAY_NAME = {None: "AI Chief of Staff (Starter)", "personal": "AI Chief of Staff (Personal)"}


def src_path(edition: dict, rel: str) -> Path:
    """The variant's file if it has one, else the base source file."""
    if edition.get("variant"):
        own = SRC / edition["variant"] / rel
        if own.is_file():
            return own
    return SRC / rel


def load_skills(edition: dict) -> list[dict]:
    folder = SRC / edition["variant"] / "skills" if edition.get("variant") else SRC / "skills"
    skills = sorted((parse_skill(p) for p in folder.glob("*.md")), key=lambda s: s["order"])
    orders = [s["order"] for s in skills]
    if orders != list(range(len(skills))):
        fail(f"{folder}: skill orders must run 0..{len(skills) - 1}, got {orders}")
    return skills


def load_editions() -> list[dict]:
    editions = [{"id": "generic", "client": None, "variant": None, "platforms": list(PLATFORMS),
                 "rules": "", "rules_short": "", "hooks": {}, "out": OUT / "generic"},
                {"id": "personal", "client": None, "variant": "personal", "platforms": ["claude"],
                 "rules": "", "rules_short": "", "hooks": {}, "out": OUT / "personal"}]
    if not CLIENTS_LIST.is_file():
        print("  no build/clients.local.json: building the generic edition only")
        return editions
    for entry in json.loads(CLIENTS_LIST.read_text(encoding="utf-8"))["clients"]:
        folder = Path(entry).expanduser()
        if not folder.is_dir():
            fail(f"clients.local.json lists {folder}, which does not exist")
        if ROOT in folder.resolve().parents:
            fail(f"{folder} is inside this public repo; client config must live elsewhere")
        meta = json.loads((folder / "client.json").read_text(encoding="utf-8"))
        for p in meta["platforms"]:
            if p not in PLATFORMS:
                fail(f"client {meta['id']}: unknown platform {p!r}")
        out = (folder / meta.get("out", "../build")).resolve()
        if ROOT in out.parents or out == ROOT:
            fail(f"client {meta['id']}: output {out} is inside this public repo")
        hooks = {}
        if (folder / "hooks").is_dir():
            for h in sorted((folder / "hooks").glob("*.md")):
                hooks[h.stem] = h.read_text(encoding="utf-8")
        variant = meta.get("variant")
        if variant is not None and variant not in VARIANTS:
            fail(f"client {meta['id']}: unknown variant {variant!r}")
        editions.append({
            "id": meta["id"],
            "client": meta["id"],
            "variant": variant,
            "name": meta.get("name", meta["id"]),
            "platforms": meta["platforms"],
            "rules": (folder / "rules.md").read_text(encoding="utf-8").strip(),
            "rules_short": (folder / "rules-short.md").read_text(encoding="utf-8").strip(),
            "hooks": hooks,
            "out": out,
        })
    return editions


def render(text: str, platform: str, edition: dict, version: str, where: str) -> str:
    def partial(match: re.Match) -> str:
        path = src_path(edition, f"partials/{match.group(1)}.md")
        if not path.is_file():
            fail(f"{where}: no partial named {match.group(1)!r}")
        return path.read_text(encoding="utf-8").rstrip("\n")

    out = PARTIAL_RE.sub(partial, text)

    if not out.endswith("\n"):
        out += "\n"

    def hook(match: re.Match) -> str:
        name = match.group(1)
        hooks_seen.add(name)
        if name in edition["hooks"]:
            value = edition["hooks"][name]
            # a hook on its own lines keeps its line shape
            if match.re is LINE_HOOK_RE and value and not value.endswith("\n"):
                value += "\n"
            return value
        return match.group(2)

    out = HOOK_RE.sub(hook, LINE_HOOK_RE.sub(hook, out))

    def keep(match: re.Match) -> str:
        tag = match.group(1)
        if tag not in PLATFORMS:
            fail(f"{where}: unknown block tag {{{{#{tag}}}}}; client text belongs in a hook")
        return match.group(2) if tag == platform else ""

    # blocks of different tags may nest, so resolve until nothing changes
    while True:
        new = BLOCK_RE.sub(keep, LINE_BLOCK_RE.sub(keep, out))
        if new == out:
            break
        out = new

    # a client token on a line of its own disappears, line and all, when empty
    for token, value in (("{{CLIENT_RULES}}", edition["rules"]),
                         ("{{CLIENT_RULES_SHORT}}", edition["rules_short"])):
        out = out.replace(token + "\n", value + "\n" if value else "")
        out = out.replace(token, value)
    out = out.replace("{{MANUAL}}", MANUAL_NAME[platform])
    out = out.replace("{{AI}}", AI_NAME[platform])
    out = out.replace("{{FOLDER_NAME}}", FOLDER_NAME[platform])
    out = out.replace("{{VERSION}}", version)
    # an empty line left where a block or token vanished
    out = re.sub(r"[ \t]+\n", "\n", out)
    out = re.sub(r"\n{3,}", "\n\n", out)

    leftover = re.findall(r"\{\{[^}]*\}\}", out)
    if leftover:
        fail(f"{where} [{platform}/{edition['id']}]: unresolved markup {sorted(set(leftover))}")
    return out.strip() + "\n"


def parse_skill(path: Path) -> dict:
    match = FRONTMATTER_RE.match(path.read_text(encoding="utf-8"))
    if not match:
        fail(f"{path.name}: missing frontmatter")
    meta: dict = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    for required in ("name", "order", "description"):
        if required not in meta:
            fail(f"{path.name}: frontmatter missing {required!r}")
    meta["order"] = int(meta["order"])
    meta["body"] = match.group(2)
    meta["source"] = path.name
    if path.name != f"{meta['order']}-{meta['name']}.md":
        fail(f"{path.name}: file name should be {meta['order']}-{meta['name']}.md")
    return meta


# ----------------------------------------------------------------------------
# platforms
# ----------------------------------------------------------------------------


def zip_dir(zip_path: Path, base: Path, prefix: str = "") -> None:
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(base.rglob("*")):
            if f.is_file() and f.name != ".DS_Store":
                info = zipfile.ZipInfo(prefix + str(f.relative_to(base)), FIXED_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                zf.writestr(info, f.read_bytes())


def templates(platform: str, edition: dict, version: str) -> dict[str, str]:
    out = {MANUAL_NAME[platform]: render(
        src_path(edition, "templates/_manual.md").read_text(encoding="utf-8"),
        platform, edition, version, "templates/_manual.md")}
    for name in PROFILE_FILES:
        out[name] = render(src_path(edition, f"templates/{name}").read_text(encoding="utf-8"),
                           platform, edition, version, f"templates/{name}")
    return out


def build_claude(skills, edition, version, dest: Path) -> None:
    plugin = dest / "plugin"
    tmpl = templates("claude", edition, version)
    for s in skills:
        desc = render(s["description"], "claude", edition, version, s["source"]).strip()
        if len(desc) > MAX_DESCRIPTION:
            fail(f"{s['source']}: description over {MAX_DESCRIPTION} characters")
        body = render(s["body"], "claude", edition, version, s["source"])
        front = f'---\nname: {s["name"]}\ndescription: "{desc.replace(chr(34), chr(39))}"\n---\n\n'
        write(plugin / "skills" / s["name"] / "SKILL.md", front + body)
        if s["name"] == "setup":
            for name, text in tmpl.items():
                write(plugin / "skills" / "setup" / "templates" / name, text)

    suffix = "".join(f"-{x}" for x in (edition.get("variant"), edition["client"]) if x)
    manifest = {
        "name": f"ai-chief-of-staff-starter{suffix}",
        "displayName": DISPLAY_NAME[edition.get("variant")],
        "version": version,
        "description": "A simplified AI chief of staff you can set up in ten minutes. "
                       "It drafts. It never sends. Say 'set me up' to start.",
        "author": {"name": "The NoW of Work", "url": "https://www.nowofwork.com"},
        "homepage": "https://www.nowofwork.com",
        "license": "MIT",
    }
    write(plugin / ".claude-plugin" / "plugin.json", json.dumps(manifest, indent=2) + "\n")
    write(dest / "INSTALL.md", render(src_path(edition, "docs/INSTALL.md").read_text(encoding="utf-8"),
                                      "claude", edition, version, "docs/INSTALL.md"))
    zip_dir(dest / "AI Chief of Staff.zip", plugin)
    uploads = dest / "skill-uploads"
    uploads.mkdir(parents=True, exist_ok=True)
    for s in skills:
        zip_dir(uploads / f"{s['name']}.zip", plugin / "skills" / s["name"], prefix=f"{s['name']}/")


CHATGPT_HEADER = """> **{name}** · AI Chief of Staff (Starter) v{version}
> {description}
>
> This is one of the chief of staff's prompt files. It lives in the Chief of Staff
> project's files and runs under the project instructions. Follow it in full.

---

"""


def build_chatgpt(skills, edition, version, dest: Path) -> None:
    tmpl = templates("chatgpt", edition, version)
    instructions = tmpl[MANUAL_NAME["chatgpt"]]
    if len(instructions) > CHATGPT_INSTRUCTIONS_LIMIT:
        errors.append(f"{edition['id']}: PROJECT-INSTRUCTIONS.md is {len(instructions)} "
                      f"characters; the instructions box may hold only {CHATGPT_INSTRUCTIONS_LIMIT}")
    write(dest / MANUAL_NAME["chatgpt"], instructions)

    for s in skills:
        desc = render(s["description"], "chatgpt", edition, version, s["source"]).strip()
        body = render(s["body"], "chatgpt", edition, version, s["source"])
        if s["name"] == "setup":
            # ChatGPT setup has no templates folder: the three profile files ride in the prompt
            body += "\n---\n\n## Appendix: the three profile files\n\nBuild each file in exactly this shape.\n"
            for name in PROFILE_FILES:
                body += f"\n### {name}\n\n````markdown\n{tmpl[name].strip()}\n````\n"
        header = CHATGPT_HEADER.format(name=s["name"], description=desc, version=version)
        write(dest / "prompts" / f"{s['order']}-{s['name']}.md", header + body)

    write(dest / "INSTALL.md", render(src_path(edition, "docs/INSTALL.md").read_text(encoding="utf-8"),
                                      "chatgpt", edition, version, "docs/INSTALL.md"))
    staging = dest.parent / "_chatgpt_zip"
    if staging.exists():
        shutil.rmtree(staging)
    root = staging / "AI Chief of Staff"
    shutil.copytree(dest, root)
    zip_dir(dest / "AI Chief of Staff - ChatGPT.zip", staging)
    shutil.rmtree(staging)


# ----------------------------------------------------------------------------


def main() -> None:
    version = (SRC / "VERSION").read_text(encoding="utf-8").strip()
    print(f"Building AI Chief of Staff Starter v{version}")

    editions = load_editions()

    if OUT.exists():
        shutil.rmtree(OUT)
    for edition in editions:
        skills = load_skills(edition)
        for platform in edition["platforms"]:
            # only the platform folder is cleared, never anything else beside it
            dest = edition["out"] / platform
            if dest.exists():
                shutil.rmtree(dest)
            (build_claude if platform == "claude" else build_chatgpt)(
                skills, edition, version, dest)
            print(f"  {edition['id']}/{platform}: {len(skills)} skills -> {dest}")
        unknown = set(edition["hooks"]) - hooks_seen
        if unknown:
            fail(f"client {edition['id']}: hooks/ has {sorted(unknown)}, which the source never names")

    if errors:
        for e in errors:
            print(f"BUILD FAILED: {e}", file=sys.stderr)
        raise SystemExit(1)
    print("Done.")


if __name__ == "__main__":
    main()
