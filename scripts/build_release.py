"""Build both @@@ entry points from one source; Python standard library only."""
from pathlib import Path
import hashlib
import json
import re
import struct
import zipfile

ROOT = Path(__file__).resolve().parents[1]
STAMP = (2026, 12, 4, 0, 0, 0)
GUIDES = ("README.md", "README.pt-BR.md", "README.es.md", "README.zh-CN.md", "README.hi.md", "README.ar.md")
CORE = ("SKILL.md", "agents/openai.yaml", "LICENSE")
CLAUDE_DIRECTORY = "directory/claude"

def require(ok, message):
    if not ok:
        raise ValueError(message)

def write(relative, data):
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

def listing_icon(png):
    # Keep the encoded pixels and color information. The original retains its C2PA data.
    chunks = [png[:8]]
    offset = 8
    while offset < len(png):
        length, kind = struct.unpack_from(">I4s", png, offset)
        end = offset + length + 12
        require(end <= len(png), "Truncated icon chunk")
        if kind != b"caBX":
            chunks.append(png[offset:end])
        offset = end
    return b"".join(chunks)

def make_zip(path, entries):
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, data in sorted(entries.items()):
            info = zipfile.ZipInfo("aaa/" + name, STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)
    with zipfile.ZipFile(path) as z:
        require(z.testzip() is None, "Bad ZIP CRC")
        require(set(z.namelist()) == {"aaa/" + n for n in entries}, "Wrong ZIP inventory")
        for name, data in entries.items():
            require(z.read("aaa/" + name) == data, "ZIP content differs: " + name)

def main():
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Invalid VERSION")
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    require(manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "Wrong plugin schema")
    require(manifest["name"] == "aaa" and manifest["version"] == version, "Plugin identity/version mismatch")
    require(not any(k in manifest for k in ("apps", "mcpServers", "skills", "interface")), "Nonportable manifest")
    interface = manifest["extensions"]["com.openai"]["interface"]
    require(0 < len(interface["displayName"]) <= 30 and interface["category"] == "Productivity", "Invalid presentation")
    require(0 < len(interface["shortDescription"]) <= 30, "Subtitle exceeds 30 characters")
    starter = interface["defaultPrompt"]
    require(0 < len(starter) <= 128 and "@" not in starter and "\n" not in starter, "Invalid directory starter")
    require(isinstance(interface["capabilities"], list), "Capabilities must be an array")
    claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    require(claude["name"] == "aaa" and claude["version"] == version, "Claude identity/version mismatch")
    icon = (ROOT / "assets/icon.png").read_bytes()
    require(icon[:8] == bytes([137,80,78,71,13,10,26,10]) and len(icon) <= 5 * 1024 * 1024, "Invalid PNG")
    width, height = struct.unpack(">II", icon[16:24])
    require(width == height and 256 <= width <= 4096, "Invalid icon dimensions")
    require(interface["logo"] == interface["composerIcon"] == claude["icon"] == "./assets/icon.png", "Icon path mismatch")
    for t in manifest["extensions"]["com.openai"]["publication"]["translations"].values():
        require(0 < len(t["subtitle"]) <= 30 and 0 < len(t["description"]) <= 4000, "Invalid translation")
    for declaration in (manifest, claude):
        require("apps" not in declaration and "mcpServers" not in declaration, "Unexpected app/server")
    core = {}
    for name in CORE:
        p = ROOT / name
        require(p.is_file() and not p.is_symlink(), "Missing/unsafe source: " + name)
        core[name] = p.read_bytes()
    skill = core["SKILL.md"].decode("utf-8")
    require(skill.startswith("---\nname: aaa\ndescription: "), "Skill frontmatter mismatch")
    header, body = skill[4:].split("\n---\n", 1)
    body = body.lstrip("\n")
    require(len(header.splitlines()) == 2, "Unexpected frontmatter")
    require(0 < len(header.splitlines()[1].removeprefix("description: ")) <= 1024, "Description length")
    require(len(skill.splitlines()) < 500 and len(body) <= 8000, "Skill exceeds budget")
    require("\ufffd" not in skill and "TODO" not in skill, "Corrupt/unfinished skill")
    require("allow_implicit_invocation: true" in core["agents/openai.yaml"].decode(), "Invocation policy missing")
    shortcut = (ROOT / "SHORTCUT.txt").read_text(encoding="utf-8")
    require(0 < len(shortcut) <= 1500 and "@@@" in shortcut, "Invalid compact fallback")
    write("aaa-instructions.txt", body.encode("utf-8"))
    for name, data in core.items():
        write("skills/aaa/" + name, data)
    directory_manifest = {
        "name": "uppercut-task-resume",
        "version": version,
        "description": claude["description"],
        "author": claude["author"],
        "homepage": claude["homepage"],
        "repository": claude["repository"],
        "license": claude["license"],
    }
    directory_files = {
        ".claude-plugin/plugin.json": (json.dumps(directory_manifest, indent=2) + "\n").encode("utf-8"),
        ".claude-plugin/icon.png": listing_icon(icon),
        "skills/aaa/SKILL.md": core["SKILL.md"],
        "LICENSE": core["LICENSE"],
    }
    for name, data in directory_files.items():
        write(f"{CLAUDE_DIRECTORY}/{name}", data)
    directory_readme = ROOT / CLAUDE_DIRECTORY / "README.md"
    require(len(directory_readme.read_text(encoding="utf-8").split()) >= 40, "Claude directory README too short")
    inventory = {path.relative_to(directory_readme.parent).as_posix()
                 for path in directory_readme.parent.rglob("*") if path.is_file()}
    require(inventory == set(directory_files) | {"README.md"}, "Unexpected Claude directory files")
    combined = dict(core)
    combined["plugin.json"] = (ROOT / "plugin.json").read_bytes()
    for name in ("assets/icon.png", ".claude-plugin/plugin.json", "PRIVACY.md", "TERMS.md"):
        combined[name] = (ROOT / name).read_bytes()
    combined["VERSION"] = (version + "\n").encode()
    combined.update({"skills/aaa/" + name: data for name, data in core.items()})
    make_zip(ROOT / "downloads/aaa.zip", combined)
    make_zip(ROOT / "downloads/aaa-skill.zip", core)
    sha = lambda data: hashlib.sha256(data).hexdigest()
    names = ("aaa.zip", "aaa-skill.zip")
    hashes = {n: sha((ROOT / "downloads" / n).read_bytes()) for n in names}
    info = {"version": version, "publisher": "Uppercut Studio", "package_id": "aaa",
            "canonical_skill_sha256": sha(core["SKILL.md"]), "files": hashes,
            "note": "Combined package and minimal skill share identical instructions. Host import and activation vary."}
    write("downloads/manifest.json", (json.dumps(info, indent=2) + "\n").encode())
    write("downloads/SHA256SUMS.txt", "".join(h + "  " + n + "\n" for n, h in hashes.items()).encode())
    nav = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()[0]
    for name in GUIDES:
        text = (ROOT / name).read_text(encoding="utf-8")
        require(text.splitlines()[0] == nav and "\ufffd" not in text, "Guide mismatch: " + name)
        require("AI_START.md" in text and "aaa-skill.zip" in text, "Missing setup choice: " + name)
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" not in target and not target.startswith("#"):
                require((ROOT / target.split("#")[0]).is_file(), "Broken guide link: " + target)
    arabic = (ROOT / "README.ar.md").read_text(encoding="utf-8")
    require('<div dir="rtl">' in arabic and "</div>" in arabic, "Arabic direction missing")
    require((ROOT / "docs/brand/social-preview.jpg").is_file(), "Missing header art")
    out = ROOT / "dist" / version
    out.mkdir(parents=True, exist_ok=True)
    for name in (*names, "manifest.json", "SHA256SUMS.txt"):
        (out / name).write_bytes((ROOT / "downloads" / name).read_bytes())
    (out / "SKILL.md").write_bytes(core["SKILL.md"])
    (out / "aaa-instructions.txt").write_bytes(body.encode())
    changes = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    section = re.search(r"^## " + re.escape(version) + r"[^\n]*\n(.*?)(?=^## |\Z)", changes, re.M | re.S)
    require(section is not None, "Missing version notes")
    notes = "**One skill, two supported package shapes. Start with aaa.zip for plugin import; use aaa-skill.zip for a strict skill uploader.**\n\n" + section.group(1).strip() + "\n"
    (out / "RELEASE_NOTES.md").write_bytes(notes.encode())
    print(json.dumps({"version": version, "combined_files": len(combined), "minimal_files": len(core), "hashes": hashes}))

if __name__ == "__main__":
    main()
