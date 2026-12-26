#!/usr/bin/env python3
"""Caught Red-Pawed: The Guilty Dog Christmas Picture Contest.

Copies the square entry picture (entry.png, 1024x1024) to
$OUTPUT_DIR/entry.png. The picture: a golden retriever in a crooked
Santa hat, turkey bone in its mouth, gravy and cranberry sauce down
its chest, one paw on a shattered plate beside the ruined Christmas
dinner, pleading side-eye trying to look innocent. Standard library
only, no network, deterministic.
"""
import os, shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError(src)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))

if __name__ == "__main__":
    main()
