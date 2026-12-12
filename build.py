from argparse import ArgumentParser
from hashlib import file_digest
from io import BytesIO
from pathlib import Path
from shutil import copyfileobj
from tempfile import TemporaryDirectory
from urllib.parse import quote
from urllib.request import urlopen
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import json
import tomllib


ROOT = Path(__file__).resolve().parent
EXTENSION = ROOT / "latex-theme"
EXTENSION_ID = "yalecheng404.latex"
THEME = "themes/latex"
FONT_SOURCE = (
    "https://raw.githubusercontent.com/Keldos-Li/typora-latex-theme-fonts/"
    "218f429ac0423eefd998d932ea22bfed5ad5391a/"
)
WESTERN_FONTS = {
    "lmroman10-regular.otf", "lmroman10-bold.otf", "lmroman10-italic.otf",
    "lmroman10-bolditalic.otf", "lmmono10-regular.otf", "lmmono10-italic.otf",
}
CHINESE_FONTS = (
    (
        "General platform/Family Song.zip",
        "ffd8a3b03691dd7344cd3570c3b45d57c616f413397844545c8e3a0c175d303c",
        (
            ("Family Song/FmlSong-Regular.ttf", "Family Song", 400, "normal"),
            ("Family Song/FmlSong-Black.ttf", "Family Song", 900, "normal"),
            ("Family Song/FmlSong-Italic.ttf", "Family Song", 400, "italic"),
            ("Family Song/FmlSong-BlackItalic.ttf", "Family Song", 900, "italic"),
        ),
    ),
    (
        "macOS/FZHT_Document.TTF.zip",
        "cb34aecc6485643fa90cc6832546d6170dde37779dc7d73cac5215b528ac6c70",
        (("FZHT_Document.TTF", "方正公文黑体", 400, "normal"),),
    ),
    (
        "macOS/FZKT_Document.TTF.zip",
        "55675de318040a39c293c602966ce5ddf13e7de2794060fed7952bef99267ba1",
        (("FZKT_Document.TTF", "方正公文楷体", 400, "normal"),),
    ),
    (
        "macOS/FZFS_Document.TTF.zip",
        "5edfa243b5941fb70e3e50a79ca0e04f468168694dd2e38dbf8a774929137f37",
        (("FZFS_Document.TTF", "方正公文仿宋", 400, "normal"),),
    ),
)


def sha256(path):
    with path.open("rb") as file:
        return file_digest(file, "sha256").hexdigest()


def font_archive(source, checksum, cache, temporary):
    cached = cache / Path(source).name
    if not cached.is_file() or sha256(cached) != checksum:
        download = temporary / cached.name
        with urlopen(FONT_SOURCE + quote(source), timeout=60) as response, download.open("wb") as file:
            copyfileobj(response, file)
        if sha256(download) != checksum:
            raise ValueError(f"SHA-256 mismatch: {source}")
        download.replace(cached)
    return ZipFile(cached)


def write_entry(package, name, source):
    info = ZipInfo(name)
    info.compress_type = ZIP_DEFLATED
    with package.open(info, "w") as output:
        copyfileobj(source, output)


def family_song_font(archive, member, cache, temporary):
    cache.mkdir(exist_ok=True)
    font = cache / (Path(member).stem + ".woff")
    if not font.is_file():
        pending = temporary / font.name
        try:
            from fontTools.ttLib import TTFont
        except ImportError as exc:
            raise SystemExit("Building Family Song requires FontTools. See README.md.") from exc
        raw = BytesIO(archive.read(member))
        with TTFont(raw, recalcBBoxes=False, recalcTimestamp=False) as face:
            if Path(member).name == "FmlSong-Black.ttf":
                # Recompile the upstream variation mappings in Unicode order for WebView2.
                for subtable in face["cmap"].tables:
                    if subtable.format == 14:
                        subtable.ensureDecompiled()
            face.flavor = "woff"
            face.save(pending, reorderTables=False)
        pending.replace(font)
    return font


def build(local):
    manifest_path = "typora-extension.json"
    config_path = f"{THEME}/theme.toml"
    manifest = json.loads((EXTENSION / manifest_path).read_text(encoding="utf-8"))
    theme = (EXTENSION / config_path).read_text(encoding="utf-8")
    config = tomllib.loads(theme)
    if manifest["id"] != EXTENSION_ID or manifest["contributes"] != {
        "themes": [THEME], "templates": "templates", "snippets": "snippets",
    }:
        raise ValueError("The extension manifest does not match the expected ID and package layout.")
    if config["css"] != "theme.css" or sorted(font["src"] for font in config["fonts"]) != [
        f"fonts/{name}" for name in sorted(WESTERN_FONTS)
    ]:
        raise ValueError("The theme must reference its stylesheet and the six Latin Modern fonts.")

    files = [
        manifest_path, f"{THEME}/theme.css", f"{THEME}/cover-crest.png",
        "templates/双语论文.md", "snippets/课程论文封面.md",
        *(f"{THEME}/fonts/{name}" for name in sorted(WESTERN_FONTS)),
        *(f"{THEME}/fonts/{name}" for name in ("GUST-FONT-LICENSE.txt", "LPPL-1.3c.txt", "NOTICE.md")),
    ]
    dist = ROOT / "dist"
    target = dist / ("local/latex-local.typora-extension" if local else "latex.typora-extension")
    target.parent.mkdir(parents=True, exist_ok=True)
    cache = target.parent / "font-cache"
    with TemporaryDirectory(dir=target.parent) as directory:
        temporary = Path(directory)
        pending = temporary / target.name
        with ZipFile(pending, "w") as package:
            for name in files:
                with (EXTENSION / name).open("rb") as file:
                    write_entry(package, name, file)
            for name in ("LICENSE", "credits.md"):
                with (ROOT / name).open("rb") as file:
                    write_entry(package, name, file)
            if local:
                cache.mkdir(exist_ok=True)
                for source, checksum, faces in CHINESE_FONTS:
                    with font_archive(source, checksum, cache, temporary) as archive:
                        for member, family, weight, style in faces:
                            name = Path(member).name
                            if family == "Family Song":
                                packed = family_song_font(
                                    archive, member, cache / f"woff-{checksum[:12]}", temporary
                                )
                                name = packed.name
                                font_file = packed.open("rb")
                            else:
                                font_file = archive.open(member)
                            with font_file:
                                write_entry(package, f"{THEME}/fonts/{name}", font_file)
                            theme += (
                                f'\n[[fonts]]\nfamily = "{family}"\nsrc = "fonts/{name}"\n'
                                f'weight = {weight}\nstyle = "{style}"\n'
                            )
            tomllib.loads(theme)
            write_entry(package, config_path, BytesIO(theme.encode("utf-8")))
        with ZipFile(pending) as package:
            bad_entry = package.testzip()
            if bad_entry:
                raise ValueError(f"Invalid ZIP member: {bad_entry}")
        pending.replace(target)
    return target


if __name__ == "__main__":
    parser = ArgumentParser(description="Build the LaTeX-style templates for Typora 2.")
    parser.add_argument("--local", action="store_true", help="Include the Chinese fonts for local use.")
    print(build(parser.parse_args().local).relative_to(ROOT))
