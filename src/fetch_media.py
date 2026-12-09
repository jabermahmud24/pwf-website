#!/usr/bin/env python3
"""
Copies every photo and PDF the site uses from the old website into docs/media/,
and makes smaller copies of photos (docs/media/thumbs/) for faster pages.

    python3 src/fetch_media.py      (then run python3 src/build.py again)

Files that are already downloaded are skipped, so it is safe to run many times.
"""
import json
import os
import sys
import urllib.request
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs")
OLD_SITE = os.environ.get("PWF_OLD_SITE", "https://peopleswelfarefoundation.org/")

try:
    from PIL import Image, ImageOps
except ImportError:  # thumbnails are optional
    Image = None


def download(old, new):
    dest = os.path.join(OUT, new)
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return "skip"
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    url = OLD_SITE + quote(old)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (PWF site build)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    with open(dest, "wb") as f:
        f.write(data)
    return "ok"


def make_thumb(new):
    if Image is None or not new.startswith("media/img/"):
        return
    src = os.path.join(OUT, new)
    base = os.path.splitext(os.path.basename(new))[0] + ".jpg"
    dest = os.path.join(OUT, "media", "thumbs", base)
    if os.path.exists(dest) or new.lower().endswith(".ico"):
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    try:
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            if im.width <= 720:
                return
            im.thumbnail((720, 720 * 4))
            im.convert("RGB").save(dest, "JPEG", quality=78, optimize=True, progressive=True)
    except Exception as exc:  # a broken image should not stop the build
        print(f"  thumbnail failed for {new}: {exc}")


def main():
    manifest_path = os.path.join(ROOT, "src", "media_manifest.json")
    if not os.path.exists(manifest_path):
        sys.exit("Run python3 src/build.py first (it writes src/media_manifest.json).")
    with open(manifest_path, encoding="utf-8") as f:
        manifest = json.load(f)
    ok = skip = fail = 0
    for old, new in manifest.items():
        try:
            res = download(old, new)
            ok += res == "ok"
            skip += res == "skip"
            make_thumb(new)
        except Exception as exc:
            fail += 1
            print(f"  could not download {old}: {exc}")
    print(f"Downloaded {ok}, already had {skip}, failed {fail} (of {len(manifest)})")


if __name__ == "__main__":
    main()
