"""Capture 1280x800 preview screenshots of all built sites into _site/previews/."""

import functools
import http.server
import json
import pathlib
import posixpath
import threading
import urllib.parse
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "sites.json"
SITE_DIR = ROOT / "_site"
PREVIEWS_DIR = SITE_DIR / "previews"


class SubpathHandler(http.server.SimpleHTTPRequestHandler):
    """Serve _site/ under both / and /<repo_name>/ so Vite base paths resolve locally."""

    def __init__(self, *args, directory: str, repo_prefix: str, **kwargs) -> None:
        self.repo_prefix = repo_prefix.rstrip("/")
        super().__init__(*args, directory=directory, **kwargs)

    def translate_path(self, path: str) -> str:
        clean = urllib.parse.urlsplit(path).path
        if clean.startswith(self.repo_prefix + "/"):
            clean = clean[len(self.repo_prefix):]
        elif clean == self.repo_prefix:
            clean = "/"
        clean = posixpath.normpath(urllib.parse.unquote(clean))
        parts = [p for p in clean.split("/") if p and p not in (".", "..")]
        resolved = pathlib.Path(self.directory)
        for part in parts:
            resolved = resolved / part
        return str(resolved)

    def log_message(self, format: str, *args) -> None:  # noqa: A002
        return


def main() -> None:
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    repo_name = data["repo"].split("/", 1)[1]
    sites = data["sites"]

    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)

    handler = functools.partial(
        SubpathHandler,
        directory=str(SITE_DIR),
        repo_prefix=f"/{repo_name}",
    )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                viewport={"width": 1280, "height": 800},
                device_scale_factor=1,
            )
            page = context.new_page()

            for site in sites:
                slug = site["slug"]
                index_file = SITE_DIR / slug / "index.html"
                if not index_file.exists():
                    print(f"Skipping {slug}: {index_file} not found.", flush=True)
                    continue

                url = f"http://127.0.0.1:{port}/{repo_name}/{slug}/"
                out_file = PREVIEWS_DIR / f"{slug}.jpg"
                print(f"Capturing {slug} -> {out_file.name}", flush=True)
                try:
                    try:
                        page.goto(url, wait_until="networkidle", timeout=20000)
                    except Exception:
                        page.goto(url, wait_until="load", timeout=20000)
                    page.wait_for_timeout(1200)
                    page.screenshot(path=str(out_file), type="jpeg", quality=86)
                except Exception as exc:
                    print(f"Warning: failed to capture {slug}: {exc}", flush=True)

            browser.close()
    finally:
        server.shutdown()


if __name__ == "__main__":
    main()
