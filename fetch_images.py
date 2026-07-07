#!/usr/bin/env python3
"""
fetch_images.py — download the pub photos for the Aberdeen crawl site.

Run this once, locally, before you deploy:

    python3 fetch_images.py

It saves one photo per pub into ./images/ using the exact filenames the page
expects, so index.html will use the local copies instead of hotlinking Google.
No third-party packages needed — standard library only (Python 3.7+).

The URLs point at Google's place-photo CDN. Those links can rot over time; if a
download fails, swap in your own photo under the same filename and you're set.
"""

from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

# Requested size for the download (16:9 to match the layout). Bump for sharper.
SIZE = "w1200-h675"

# filename -> base photo URL (size suffix is added below)
PHOTOS = {
    "1-aitchies.jpg":         "https://lh3.googleusercontent.com/place-photos/AJRVUZOO27vMw6IrKuFNcOLecavvahEZfb0_9iSxY9icy469AfOd-60DKBnPYkMABlLeYpV06vzbhwDVrGr2nbJM7R4daN3o0ZBe3dLqcJQPAdRmqaJmNUmRlqA-lM_cv61ubomQgYyG9lrOp7K8",
    "2-casc.jpg":             "https://lh3.googleusercontent.com/place-photos/AJRVUZMrrsBIxnS6mAY5TqDuUcMuN1FxjAXHnK5-Hzuv-wgBJpsIwPwmXLn_-xHRwPC6srcVkW9x65F9MPmNiVKCJy7pxDKXW0Va2lXh_X8zga-4JP4JJSq4U8xbSfSKMu_Sm_N3Yq4aMIiszMXiRg",
    "3-the-grill.jpg":        "https://lh3.googleusercontent.com/place-photos/AJRVUZOyYJXK8vFciDxQt4SSZiY0vbzv4Katsah8W8iCRoZPFoUcKd1E3pVw7vAzzgNtKC38RZ7172Ucl7eg5i5vhj5K1tNGik2MOSUG_MFq4MP39A0PhqyoER3VEQxkthwhJPU5lsrH2Lf8LZxDlYM",
    "4-prince-of-wales.jpg":  "https://lh3.googleusercontent.com/place-photos/AJRVUZNDBGaYMgO-NE6GiPc7YGxhv6a9DAHgisfNJJf06auGyNsCNyGr8tAQZYegGwJTQVLeflRqT_N66udQ74MFWDFvDezKoU4TEG_tXmq7B85pdFbFhpBz4fV77mrR5BWju6tmlVBoeDM1EtS39b0",
    "5-ma-camerons.jpg":      "https://lh3.googleusercontent.com/place-photos/AJRVUZNj_ju5r0GCvIyHIF5zLlhshNZ2WJPPy0Sur-0gs3YnNyux_55z2IM26Nqzab2FPxgliqVUKCqj_WIK7tmrlVEdNQRZ7VS_XrZfJ9fm4CwA_1TjSZ3itOpDQlRNNg-fmCZVgidn9j_9KgR86A",
    "6-old-blackfriars.jpg":  "https://lh3.googleusercontent.com/place-photos/AJRVUZNbg9nVpEKKy_m2k_VwtADQjQXDz08422nQu6GmVXE9n-iX-Vaojr2gOUlcSXtAef1ikssOB0y9_K7lTvDiqZPG0EDCfKcZzjbixrRGUwVY5pXvuHmIPvXu0CnCZC_dY-iAfW6CCJwleHZjdK8",
    "7-blue-lamp.jpg":        "https://lh3.googleusercontent.com/place-photos/AJRVUZOfXyQT7lqq1VsYcAT88SqHi8hXk-joWUEWuk8wXqpypHkJCBgjIU413-5drq3heM5O6N9T7mRreTuCaAVuJqm06PMYZimIjnqyuKLi56ngj2Gsucwt-fZQxf3lV2QUIseEPI1xafFgjUEf9A",
    "8-st-machar.jpg":        "https://lh3.googleusercontent.com/place-photos/AJRVUZP3S0fMai_vkKoologKsppu3FR-c8RsDXLmXqGvzQCE4yjPGgQT_MYALLwAF-v0k10fAOuTpvSgYfHcRlW9lhoangHLfG8iYJr8rsN1nnxKmoxladuc0D3sYI1U8sLXJjGH9HQaCPs6VHL_LAQHeP_6",
}

IMAGES_DIR = Path(__file__).resolve().parent / "images"
HEADERS = {"User-Agent": "Mozilla/5.0 (crawl-image-fetcher)"}


def fetch(filename: str, base_url: str) -> bool:
    url = f"{base_url}={SIZE}"
    dest = IMAGES_DIR / filename
    try:
        req = Request(url, headers=HEADERS)
        with urlopen(req, timeout=30) as resp:
            data = resp.read()
        if not data:
            print(f"  ✗ {filename}: empty response")
            return False
        dest.write_bytes(data)
        print(f"  ✓ {filename}  ({len(data) // 1024} KB)")
        return True
    except HTTPError as e:
        print(f"  ✗ {filename}: HTTP {e.code} — link may have expired, add your own photo here")
        return False
    except (URLError, TimeoutError) as e:
        print(f"  ✗ {filename}: {e} — check your connection and retry")
        return False


def main() -> None:
    IMAGES_DIR.mkdir(exist_ok=True)
    print(f"Saving pub photos into: {IMAGES_DIR}\n")
    ok = sum(fetch(name, url) for name, url in PHOTOS.items())
    total = len(PHOTOS)
    print(f"\nDone — {ok}/{total} downloaded.")
    if ok < total:
        print("For any that failed, drop your own image in ./images/ under the same "
              "filename (the page will pick it up automatically).")


if __name__ == "__main__":
    main()
