#!/usr/bin/env python3
"""Build the minimal Qoder plugin submission ZIP at the archive root."""
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

PACKAGE_FILES = [
    (".qoder-plugin/plugin.json", ".qoder-plugin/plugin.json"),
    (".mcp.json", ".mcp.json"),
    ("skills/kk-stock-mcp/SKILL.md", "skills/kk-stock-mcp/SKILL.md"),
    ("docs/qoder-plugin.md", "README.md"),
    ("LICENSE", "LICENSE"),
]


def main() -> None:
    manifest = json.loads((ROOT / ".qoder-plugin/plugin.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    DIST.mkdir(exist_ok=True)
    out = DIST / f"kk-stock-mcp-qoder-plugin-{version}-r2.zip"
    if out.exists():
        out.unlink()
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel, arcname in PACKAGE_FILES:
            src = ROOT / rel
            if not src.is_file():
                raise SystemExit(f"missing package file: {rel}")
            zf.write(src, arcname)
    print(out)
    print(f"{out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
