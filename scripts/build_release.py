"""Validate and build the standalone @@@ skill. Python standard library only."""
from pathlib import Path
import hashlib
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ("SKILL.md", "agents/openai.yaml", "LICENSE")
STAMP = (2026, 11, 30, 0, 0, 0)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Invalid VERSION")
    for name in PACKAGE:
        path = ROOT / name
        require(path.is_file() and not path.is_symlink(), "Missing or unsafe " + name)
        require(path.resolve().is_relative_to(ROOT.resolve()), "Escaping path")
    require(not (ROOT / "plugin").exists(), "Legacy plugin wrapper must not be packaged")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    require(skill.startswith("---\nname: aaa\ndescription: "), "Invalid skill frontmatter")
    header, body = skill[4:].split("\n---\n", 1)
    body = body.lstrip("\n")
    description = header.splitlines()[1].removeprefix("description: ")
    require(len(header.splitlines()) == 2, "Unexpected frontmatter fields")
    require(0 < len(description) <= 1024, "Invalid description length")
    require(len(skill.splitlines()) < 500 and len(body) <= 8000, "Skill exceeds budget")
    require("TODO" not in skill and "\ufffd" not in skill, "Invalid skill text")
    require("$aaa" in (ROOT / "agents/openai.yaml").read_text(encoding="utf-8"), "Missing explicit invocation")
    shortcut = (ROOT / "SHORTCUT.txt").read_text(encoding="utf-8")
    require(0 < len(shortcut) <= 1500 and "@@@" in shortcut, "Invalid compact shortcut")

    guides = ("README.md", "README.pt-BR.md", "README.es.md", "README.zh-CN.md", "README.hi.md", "README.ar.md")
    nav = (ROOT / guides[0]).read_text(encoding="utf-8").splitlines()[0]
    for name in guides:
        guide = (ROOT / name).read_text(encoding="utf-8")
        require(guide.splitlines()[0] == nav, "Language switch differs: " + name)
        require("\ufffd" not in guide and "plugin/skills/" not in guide, "Stale or corrupt guide: " + name)
        for target in re.findall(r"\]\(([^)]+)\)", guide):
            if "://" not in target and not target.startswith(("#", "mailto:")):
                require((ROOT / target.split("#")[0]).is_file(), "Broken guide link: " + target)
    arabic = (ROOT / "README.ar.md").read_text(encoding="utf-8")
    require('<div dir="rtl">' in arabic and "</div>" in arabic, "Missing Arabic direction")

    # The plain text is always derived from the same canonical source.
    (ROOT / "aaa-instructions.txt").write_bytes(body.encode("utf-8"))
    out = ROOT / "dist" / version
    out.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out / "aaa.zip", "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(PACKAGE):
            entry = zipfile.ZipInfo("aaa/" + name, STAMP)
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (ROOT / name).read_bytes())
    with zipfile.ZipFile(out / "aaa.zip") as archive:
        require(archive.testzip() is None, "Archive CRC mismatch")
        require(set(archive.namelist()) == {"aaa/" + n for n in PACKAGE}, "Unexpected ZIP contents")
        for name in PACKAGE:
            require(archive.read("aaa/" + name) == (ROOT / name).read_bytes(), "Archive content mismatch")
    (out / "SKILL.md").write_bytes((ROOT / "SKILL.md").read_bytes())
    (out / "aaa-instructions.txt").write_bytes(body.encode("utf-8"))
    names = ("aaa.zip", "SKILL.md", "aaa-instructions.txt")
    sums = "".join(hashlib.sha256((out / n).read_bytes()).hexdigest() + "  " + n + "\n" for n in names)
    (out / "SHA256SUMS.txt").write_bytes(sums.encode("utf-8"))
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    section = re.search(r"^## " + re.escape(version) + r"[^\n]*\n(.*?)(?=^## |\Z)", changelog, re.M | re.S)
    require(section is not None, "Missing release notes")
    notes = "**Download aaa.zip to install the skill. No separate plugin is needed.**\n\n"
    notes += section.group(1).strip()
    notes += "\n\n[Set up once, then type @@@](https://github.com/Uppercut-Studio/aaa/blob/main/docs/INSTALL.md). "
    notes += "If your app has no skill import, use the compact saved-instructions option. Manual imports do not self-update.\n"
    (out / "RELEASE_NOTES.md").write_bytes(notes.encode("utf-8"))
    print("Validated @@@ " + version + "; 3 skill files; 4 release assets.")
    print(sums, end="")


if __name__ == "__main__":
    main()
