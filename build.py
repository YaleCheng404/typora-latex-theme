from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import json
import tomllib


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "latex-theme"
DIST = ROOT / "dist"
MANIFEST = "typora-extension.json"
COVER_SECTION = "/* Course paper cover */"


def payload(directory, names):
    files = {}
    for name in names:
        path = directory / name
        if path.suffix in {".png", ".webp", ".woff2"}:
            files[name] = path.read_bytes()
        else:
            files[name] = path.read_text(encoding="utf-8").encode("utf-8")
    return files


def package(stage, category, manifest, files, filename):
    directory = stage / "store" / category / manifest["id"]
    entries = {
        **files,
        MANIFEST: (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    }
    assets = ROOT / "assets" / "store" / category
    entries.update(payload(assets, ("README.md", "cover.webp", "screenshot.webp")))
    store_only = {"screenshot.webp"} if category == "themes" else {"cover.webp", "screenshot.webp"}
    with ZipFile(stage / filename, "w") as archive:
        for name, data in sorted(entries.items()):
            path = directory / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            if not name.startswith(".") and name not in store_only:
                entry = ZipInfo(name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
        if bad_entry := archive.testzip():
            raise ValueError(f"Invalid ZIP member: {bad_entry}")


def build():
    manifest = json.loads((SOURCE / MANIFEST).read_bytes())
    contributes = manifest["contributes"]
    theme, = contributes["themes"]
    config_path = f"{theme}/theme.toml"
    config = (SOURCE / config_path).read_text(encoding="utf-8")
    settings = tomllib.loads(config)
    style_path = f"{theme}/{settings['css']}"
    style = (SOURCE / style_path).read_text(encoding="utf-8")
    base_style, _ = style.split(COVER_SECTION)
    lite_config = config.replace('name = "LaTeX"\n', 'name = "LaTeX Lite"\n', 1)
    lite_config = "".join(
        line for line in lite_config.splitlines(keepends=True) if not line.startswith("cover-ink = ")
    )
    lite = {
        **manifest,
        "id": "yalecheng404.latex-lite",
        "name": "LaTeX Lite",
        "description": "用于 Typora 2 的中文 LaTeX 风格主题，支持明暗外观、六级标题和三线表。",
        "tags": ["Theme"],
        "contributes": {"themes": [theme]},
    }
    lite.pop("permissions")
    vendor_path = ".typora/vendor.json"
    vendor = (SOURCE / vendor_path).read_bytes()
    fonts = payload(SOURCE, [f"{theme}/{font['src']}" for font in settings["fonts"]])
    if {name: sha256(data).hexdigest() for name, data in fonts.items()} != {
        name: source["sha256"] for name, source in json.loads(vendor).items()
    }:
        raise ValueError("The theme must use the fonts listed in .typora/vendor.json.")
    shared = {
        **fonts,
        vendor_path: vendor,
        **payload(ROOT, ("LICENSE", "credits.md")),
        **payload(SOURCE, [
            f"{theme}/fonts/{name}" for name in (
                "GUST-FONT-LICENSE.txt", "LPPL-1.3c.txt", "MANIFEST-LaTeX-Paper.txt",
            )
        ]),
    }
    outline = Path(contributes["detailViews"][0]["entry"]).parent.as_posix()
    contribution_paths = [f"{outline}/{name}" for name in ("outline.html", "outline.css", "outline.js")]
    for kind in ("templates", "snippets"):
        folder = contributes[kind]
        contribution_paths.extend(f"{folder}/{file.name}" for file in (SOURCE / folder).glob("*.md"))
    full = {
        **shared,
        **payload(SOURCE, [f"{theme}/cover-crest.png", *contribution_paths]),
        config_path: config.encode("utf-8"),
        style_path: style.encode("utf-8"),
    }
    lite_files = {
        **shared,
        config_path: lite_config.encode("utf-8"),
        style_path: (base_style.rstrip() + "\n").encode("utf-8"),
    }
    store = DIST / "store"
    if DIST.resolve() != DIST or store.resolve() != store:
        raise ValueError("Build outputs must be inside the project's dist directory.")
    DIST.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=DIST) as temporary:
        stage = Path(temporary)
        packages = ("latex.typora-extension", "latex-lite.typora-theme")
        package(stage, "extensions", manifest, full, packages[0])
        package(stage, "themes", lite, lite_files, packages[1])
        previous = stage / "previous-store"
        if store.is_dir():
            store.replace(previous)
        try:
            (stage / "store").replace(store)
        except OSError:
            if previous.is_dir():
                previous.replace(store)
            raise
        for filename in packages:
            (stage / filename).replace(DIST / filename)
            print(f"dist/{filename}")


if __name__ == "__main__":
    ArgumentParser(description="Build the LaTeX Theme and LaTeX Lite packages.").parse_args()
    build()
