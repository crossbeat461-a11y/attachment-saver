"""Build multi_attachment_saver XPI (forward-slash ZIP entries)."""
import os
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
VERSION = "6.8"
OUT = os.path.join(ROOT, "dist", f"multi_attachment_saver-{VERSION}.xpi")
FILES = [
    "manifest.json",
    "background.js",
    "popup.html",
    "popup.js",
    "finish.html",
    "finish.js",
    "icon.png",
    "_locales/ja/messages.json",
    "_locales/en/messages.json",
    "_locales/de/messages.json",
    "_locales/es/messages.json",
    "_locales/fr/messages.json",
    "_locales/ko/messages.json",
    "_locales/zh_CN/messages.json",
]


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    if os.path.exists(OUT):
        os.remove(OUT)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as archive:
        for rel in FILES:
            archive.write(os.path.join(ROOT, rel.replace("/", os.sep)), rel)
    print(OUT)


if __name__ == "__main__":
    main()