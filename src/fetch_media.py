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


SIZES = {
    # kind: (max width, JPEG quality, square crop)
    "thumbs": (720, 76, False),
    "medium": (1100, 76, False),
    "avatars": (240, 80, True),
}


def make_variant(new, kind):
    """Save a smaller JPEG copy of a photo in docs/media/<kind>/ for faster pages."""
    if Image is None or not new.startswith("media/img/") or new.lower().endswith(".ico"):
        return
    src = os.path.join(OUT, new)
    if not os.path.exists(src):
        return
    width, quality, square = SIZES[kind]
    base = os.path.splitext(os.path.basename(new))[0] + ".jpg"
    dest = os.path.join(OUT, "media", kind, base)
    if os.path.exists(dest):
        return
    try:
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            big_file = os.path.getsize(src) > 150_000
            if not square and im.width <= width and not big_file:
                return  # the original is already small enough
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGBA")
                bg = Image.new("RGB", im.size, (255, 255, 255))
                bg.paste(im, mask=im.split()[-1])
                im = bg
            im = im.convert("RGB")
            if square:
                side = min(im.size)
                left = (im.width - side) // 2
                top = 0 if im.height > im.width else (im.height - side) // 2  # keep faces in portraits
                im = im.crop((left, top, left + side, top + side)).resize((width, width), Image.LANCZOS)
            elif im.width > width:
                im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            im.save(dest, "JPEG", quality=quality, optimize=True, progressive=True)
    except Exception as exc:  # a broken image should not stop the build
        print(f"  could not make {kind} copy of {new}: {exc}")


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
        except Exception as exc:
            fail += 1
            print(f"  could not download {old}: {exc}")
    print(f"Downloaded {ok}, already had {skip}, failed {fail} (of {len(manifest)})")

    variants_path = os.path.join(ROOT, "src", "media_variants.json")
    if os.path.exists(variants_path):
        with open(variants_path, encoding="utf-8") as f:
            variants = json.load(f)
        for kind, files in variants.items():
            for new in files:
                make_variant(new, kind)
        print("Made smaller copies: " + ", ".join(f"{k} {len(v)}" for k, v in variants.items()))


if __name__ == "__main__":
    main()
