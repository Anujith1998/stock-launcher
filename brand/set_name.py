#!/usr/bin/env python3
"""Puts the name from brand.properties into every English text that says "Lawnchair".

Run it from anywhere after changing the name, or after merging a new Lawnchair version:

    python3 brand/set_name.py

It reads Lawnchair's own texts and writes changed copies to brand/res. It never edits Lawnchair's files.
"""
import pathlib
import re

BRAND = pathlib.Path(__file__).resolve().parent
SOURCE = BRAND.parent / "lawnchair" / "res"
FOLDERS = ["values", "values-en-rAU", "values-en-rCA", "values-en-rGB", "values-en-rIN"]
# This one describes a deal between Lawnchair and search companies, so it must keep Lawnchair's name.
KEEP = {"search_provider_sponsored_description"}
HEADER = """<?xml version="1.0" encoding="utf-8"?>
<!--
  Written by brand/set_name.py from lawnchair/res/{folder}/strings.xml. Don't edit by hand.
  Copyright 2021, Lawnchair. Licensed under the Apache License, Version 2.0.
  Changed: the app's name.
-->
<resources xmlns:xliff="urn:oasis:names:tc:xliff:document:1.2">
"""


def read_name():
    for line in (BRAND / "brand.properties").read_text(encoding="utf-8").splitlines():
        if line.startswith("name="):
            return line[len("name="):].strip()
    raise SystemExit("brand.properties has no name= line")


def main():
    name = read_name()
    safe = name.replace("&", "&amp;").replace("<", "&lt;").replace("'", "\\'").replace('"', '\\"')
    for folder in FOLDERS:
        source = SOURCE / folder / "strings.xml"
        if not source.exists():
            continue
        text = re.sub(r"<!--.*?-->", "", source.read_text(encoding="utf-8"), flags=re.S)
        changed = []
        for whole, key in re.findall(r'(<string\b[^>]*\bname="([^"]+)"[^>]*(?<!/)>.*?</string>)', text, flags=re.S):
            if "Lawnchair" in whole and key not in KEEP:
                changed.append("    " + whole.replace("Lawnchair", safe))
        target = BRAND / "res" / folder / "strings.xml"
        if not changed:
            target.unlink(missing_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(HEADER.format(folder=folder) + "\n".join(changed) + "\n</resources>\n", encoding="utf-8")
        print(f"{target.relative_to(BRAND.parent)}: {len(changed)} texts")


if __name__ == "__main__":
    main()
