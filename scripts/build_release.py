"""Validate the small @@@ package and produce reproducible release archives.

Uses the Python standard library. This is a local packaging check, not the
OpenAI portal validator or a behavioral evaluation.
"""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugin"
FILES = (
    "LICENSE",
    "assets/icon.svg",
    "plugin.json",
    "skills/aaa/SKILL.md",
    "skills/aaa/agents/openai.yaml",
)
STAMP = (2026, 11, 29, 0, 0, 0)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bounded(value, label, maximum):
    require(isinstance(value, str) and bool(value.strip()), f"Missing {label}")
    require(len(value) <= maximum, f"{label} exceeds {maximum} characters")


def validate():
    actual = sorted(p.relative_to(PLUGIN).as_posix() for p in PLUGIN.rglob("*") if p.is_file())
    require(actual == sorted(FILES), f"Unexpected or missing package files: {actual}")
    for name in FILES:
        file = PLUGIN / name
        require(not file.is_symlink(), f"Symlink not allowed: {name}")
        require(file.resolve().is_relative_to(PLUGIN.resolve()), f"Escaping path: {name}")
        file.read_text(encoding="utf-8")
    manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    require(manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "Wrong schema declaration")
    require(manifest["name"] == "aaa", "Stable plugin ID changed")
    require(manifest.get("license") == "MIT", "Unexpected license")
    require((PLUGIN / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(), "License copies differ")
    require(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]) is not None, "Invalid release version")
    bounded(manifest["description"], "description", 4000)
    require(len(manifest.get("keywords", [])) <= 25, "Too many keywords")
    extension = manifest["extensions"]["com.openai"]
    interface = extension["interface"]
    for key, maximum in {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}.items():
        bounded(interface.get(key), key, maximum)
    require(interface["category"] == "Productivity", "Unexpected category")
    prompts = interface.get("defaultPrompt", [])
    require(isinstance(prompts, list) and len(prompts) <= 3, "Invalid starter prompts")
    require(len(prompts) == len(set(prompts)), "Duplicate starter prompts")
    for prompt in prompts:
        bounded(prompt, "starter prompt", 128)
    for key in ("logo", "composerIcon"):
        ref = interface[key]
        require(ref.startswith("./") and ".." not in PurePosixPath(ref).parts, f"Unsafe {key} path")
        require(ref[2:] in FILES, f"Unpackaged {key}")
        require((PLUGIN / ref).stat().st_size <= 5 * 1024 * 1024, f"Oversized {key}")
    svg = ET.parse(PLUGIN / "assets/icon.svg").getroot()
    require(svg.tag == "{http://www.w3.org/2000/svg}svg", "Invalid SVG root")
    box = [float(x) for x in svg.attrib["viewBox"].split()]
    require(len(box) == 4 and box[2] == box[3] and box[2] >= 48, "Icon must be square and at least 48 units")
    for node in svg.iter():
        require(node.tag.split("}")[-1] not in ("script", "foreignObject"), "Active icon content")
        require(not any(k.lower().startswith("on") or k.endswith("href") for k in node.attrib), "Icon event or external reference")
    for language, translated in extension["publication"].get("translations", {}).items():
        bounded(translated.get("subtitle"), language + " subtitle", 30)
        bounded(translated.get("description"), language + " description", 4000)
    skill = (PLUGIN / "skills/aaa/SKILL.md").read_text(encoding="utf-8")
    require(skill.startswith("---\nname: aaa\ndescription: "), "Unexpected skill frontmatter")
    require("\n---\n" in skill[4:], "Unclosed skill frontmatter")
    require("TODO" not in skill, "Unfinished skill scaffold")
    description = skill.splitlines()[2].removeprefix("description: ")
    require(1 <= len(description) <= 1024, "Agent Skills description exceeds spec")
    body = skill.split("\n---\n", 1)[1].lstrip("\n")
    require(len(body) <= 8000, "Plain instruction export exceeds project 8000-character budget")
    ui = (PLUGIN / "skills/aaa/agents/openai.yaml").read_text(encoding="utf-8")
    require("$aaa" in ui, "Default prompt must explicitly invoke the skill")
    return manifest


def archive(destination, entries):
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as output:
        for relative, source in sorted(entries):
            name = PurePosixPath(relative)
            require(not name.is_absolute() and ".." not in name.parts, "Unsafe archive path")
            info = zipfile.ZipInfo(name.as_posix(), STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            output.writestr(info, source.read_bytes())
    with zipfile.ZipFile(destination) as result:
        require(result.testzip() is None, "Archive CRC mismatch")
        require(set(result.namelist()) == {name for name, _ in entries}, "Archive membership mismatch")
        for name, source in entries:
            require(result.read(name) == source.read_bytes(), f"Archive content mismatch: {name}")
    return hashlib.sha256(destination.read_bytes()).hexdigest()


def validate_guides():
    guides = ("README.md", "README.zh-CN.md", "README.hi.md", "README.es.md", "README.ar.md", "README.pt-BR.md")
    nav = (ROOT / guides[0]).read_text(encoding="utf-8").splitlines()[0]
    for name in guides:
        text = (ROOT / name).read_text(encoding="utf-8")
        require(text.splitlines()[0] == nav, f"Language switch differs: {name}")
        require(chr(0xFFFD) not in text, f"Invalid replacement character: {name}")
        require("Uppercut-Studio/retomar" not in text and "$retomar" not in text, f"Old installation path: {name}")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" in target or target.startswith(("mailto:", "#")):
                continue
            require((ROOT / target.split("#")[0]).is_file(), f"Broken link in {name}: {target}")
    arabic = (ROOT / "README.ar.md").read_text(encoding="utf-8")
    require('<div dir="rtl">' in arabic and "</div>" in arabic, "Missing Arabic direction")
    for target in guides:
        require(f"]({target})" in nav, f"Missing language choice: {target}")


def main():
    manifest = validate()
    validate_guides()
    version = manifest["version"]
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    releases = []
    entries = [(name, PLUGIN / name) for name in FILES]
    name = f"aaa-plugin-{version}.zip"
    releases.append((name, archive(out / name, entries)))
    entries = [("aaa/" + name.removeprefix("skills/aaa/"), PLUGIN / name) for name in FILES if name.startswith("skills/aaa/")]
    entries.append(("aaa/LICENSE", PLUGIN / "LICENSE"))
    name = f"aaa-skill-{version}.zip"
    releases.append((name, archive(out / name, entries)))
    source_files = [p for p in ROOT.rglob("*") if p.is_file() and not any(part in ("dist", ".git", "__pycache__") for part in p.relative_to(ROOT).parts)]
    name = f"aaa-universal-{version}.zip"
    universal = [("SKILL.md", PLUGIN / "skills/aaa/SKILL.md"), ("LICENSE", PLUGIN / "LICENSE")]
    releases.append((name, archive(out / name, universal)))
    skill = (PLUGIN / "skills/aaa/SKILL.md").read_text(encoding="utf-8")
    body = skill.split("\n---\n", 1)[1].lstrip("\n")
    name = f"aaa-instructions-{version}.txt"
    (out / name).write_bytes(body.encode("utf-8"))
    require((out / name).read_bytes() == body.encode("utf-8"), "Plain export diverged from canonical skill")
    releases.append((name, hashlib.sha256((out / name).read_bytes()).hexdigest()))
    allowed = set(FILES)
    for file in source_files:
        rel = file.relative_to(ROOT).as_posix()
        require(rel.startswith("plugin/") or rel in {".gitignore", "README.md", "AI_START.md", "llms.txt", "docs/SCIENCE.md", "docs/COPY_REVIEW.md", "README.pt-BR.md", "README.zh-CN.md", "README.hi.md", "README.es.md", "README.ar.md", "docs/LANGUAGES.md", "docs/MAINTAINING.md", "docs/MIGRATING.md", "PRIVACY.md", "REVIEW.md", "LICENSE", "CHANGELOG.md", "docs/INSTALL.md", "docs/SHORTCUT.md", "docs/brand/README.md", "docs/brand/banner.png", "docs/images/claude-01-upload.jpg", "docs/images/claude-02-file.jpg", "docs/images/claude-03-installed.jpg", "docs/images/codex-01-skills.jpg", "docs/images/codex-02-upload.jpg", "docs/images/codex-03-installed.jpg", ".github/workflows/release.yml", "scripts/build_release.py"}, f"Unexpected source file: {rel}")
    name = f"aaa-source-{version}.zip"
    releases.append((name, archive(out / name, [("aaa/" + p.relative_to(ROOT).as_posix(), p) for p in source_files])))
    (out / "SHA256SUMS.txt").write_text("".join(f"{digest}  {name}\n" for name, digest in releases), encoding="utf-8")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    section = re.search(r"^## " + re.escape(version) + r"[^\n]*\n(.*?)(?=^## |\Z)", changelog, re.M | re.S)
    require(section is not None, "Missing release notes for current version")
    notes = section.group(1).strip() + "\n\nStart with the [installation guide](https://github.com/Uppercut-Studio/aaa/blob/main/docs/INSTALL.md). Choose the skill ZIP for folder-based imports, universal ZIP for root SKILL.md imports, or instructions TXT for text-based hosts. All share one canonical instruction body.\n"
    (out / "RELEASE_NOTES.md").write_text(notes, encoding="utf-8")
    print(json.dumps({"version": version, "package_files": len(FILES), "archives": [{"file": str(out / name), "sha256": digest} for name, digest in releases]}, indent=2))


if __name__ == "__main__":
    main()
