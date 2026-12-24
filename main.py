#!/usr/bin/env python3
"""Entry program: the cat clearly did not knock over that mug.

The picture shows a chubby orange tabby sitting calmly on a kitchen
counter beside a toppled teal mug, one paw still on the mug and its
wide innocent eyes looking anywhere but at the spilled coffee.
"""
import os
import shutil


def main():
    asset = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "picture.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(asset, destination)


if __name__ == "__main__":
    main()
