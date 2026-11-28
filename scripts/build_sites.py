"""Extract and build all archived Vite sites into _site/<slug>/ for GitHub Pages."""

import base64
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "sites.json"
OUT_ROOT = ROOT / "_site"

# 1x1 transparent PNG fallback when a source archive omits an imported image asset
PLACEHOLDER_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII="
)
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
IMPORT_RE = re.compile(r"""(?:from|import)\s+['"](\.[^'"]+)['"]""")


def repair_missing_assets(project_dir: pathlib.Path) -> None:
    """Copy matching-stem images or write tiny placeholders for missing relative image imports."""
    existing_by_stem: dict[str, pathlib.Path] = {}
    for p in project_dir.rglob("*"):
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS and "node_modules" not in p.parts:
            existing_by_stem.setdefault(p.stem.lower(), p)

    src_dir = project_dir / "src"
    if not src_dir.exists():
        return

    for code_file in src_dir.rglob("*"):
        if not code_file.is_file() or code_file.suffix not in {".ts", ".tsx", ".js", ".jsx"}:
            continue
        text = code_file.read_text(encoding="utf-8", errors="ignore")
        for match in IMPORT_RE.finditer(text):
            rel = match.group(1)
            target = (code_file.parent / rel).resolve()
            if target.suffix.lower() not in IMAGE_EXTS or target.exists():
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            candidate = existing_by_stem.get(target.stem.lower())
            if candidate and candidate.exists():
                shutil.copy2(candidate, target)
            else:
                target.write_bytes(PLACEHOLDER_PNG)


def rewrite_public_paths(project_dir: pathlib.Path, base_prefix: str) -> None:
    """Prefix root-relative references to files in public/ so subpath hosting works."""
    public_dir = project_dir / "public"
    if not public_dir.exists():
        return

    public_rels = sorted(
        (
            "/" + p.relative_to(public_dir).as_posix()
            for p in public_dir.rglob("*")
            if p.is_file()
        ),
        key=len,
        reverse=True,
    )
    if not public_rels:
        return

    targets = [project_dir / "index.html"]
    src_dir = project_dir / "src"
    if src_dir.exists():
        targets.extend(
            p for p in src_dir.rglob("*")
            if p.is_file() and p.suffix in {".ts", ".tsx", ".js", ".jsx", ".css", ".html"}
        )

    clean_base = base_prefix.rstrip("/")
    for file_path in targets:
        if not file_path.exists():
            continue
        text = file_path.read_text(encoding="utf-8", errors="ignore")
        updated = text
        for rel in public_rels:
            prefixed = f"{clean_base}{rel}"
            for quote in ('"', "'", "`"):
                updated = updated.replace(f"{quote}{rel}{quote}", f"{quote}{prefixed}{quote}")
            updated = updated.replace(f"url({rel})", f"url({prefixed})")
        if updated != text:
            file_path.write_text(updated, encoding="utf-8")


def resolve_zip_path(zip_ref: str, slug: str, build_root: pathlib.Path) -> pathlib.Path:
    """Return a local Path to the archive, downloading from Release URL when needed."""
    if zip_ref.startswith(("http://", "https://")):
        downloads_dir = build_root / "_downloads"
        downloads_dir.mkdir(parents=True, exist_ok=True)
        dest = downloads_dir / f"{slug}.zip"
        print(f"Downloading {zip_ref} -> {dest.name}", flush=True)
        req = urllib.request.Request(
            zip_ref,
            headers={"User-Agent": "awesome-ai-generated-websites-builder"},
        )
        with urllib.request.urlopen(req, timeout=60) as resp, open(dest, "wb") as out:
            shutil.copyfileobj(resp, out)
        return dest
    return ROOT / zip_ref


def build_one(site: dict, repo_name: str, build_root: pathlib.Path) -> None:
    """Extract a single site archive, repair missing assets if needed, and run vite build."""
    slug = site["slug"]
    zip_path = resolve_zip_path(site["zip"], slug, build_root)
    print(f"=== Building {slug} from {zip_path.name} ===", flush=True)

    work = build_root / slug
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(work)

    entries = [p for p in work.iterdir() if p.name != "__MACOSX"]
    project_dir = entries[0] if len(entries) == 1 and entries[0].is_dir() else work

    base_prefix = f"/{repo_name}/{slug}/"
    repair_missing_assets(project_dir)
    rewrite_public_paths(project_dir, base_prefix)

    npm_cmd = "npm.cmd" if sys.platform == "win32" else "npm"
    npx_cmd = "npx.cmd" if sys.platform == "win32" else "npx"

    subprocess.run(
        [npm_cmd, "install", "--no-audit", "--no-fund", "--legacy-peer-deps"],
        cwd=project_dir,
        check=True,
    )
    out_dir = OUT_ROOT / slug
    subprocess.run(
        [npx_cmd, "vite", "build", f"--base={base_prefix}", f"--outDir={out_dir}"],
        cwd=project_dir,
        check=True,
    )


def main() -> None:
    """Build all sites listed in sites.json (or specific slugs passed as CLI args)."""
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    repo_name = data["repo"].split("/", 1)[1]
    only_slugs = set(sys.argv[1:])

    build_root = pathlib.Path(tempfile.gettempdir()) / "site-builds"
    if build_root.exists():
        shutil.rmtree(build_root, ignore_errors=True)

    for site in data["sites"]:
        if only_slugs and site["slug"] not in only_slugs:
            continue
        build_one(site, repo_name, build_root)

    shutil.rmtree(build_root, ignore_errors=True)


if __name__ == "__main__":
    main()
