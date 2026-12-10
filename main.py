#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line for 2027: Bitcoin and AI"""
import os

TEXT = "By December 2027 Bitcoin trades above $120,000 while AI agents quietly write most of the code behind the apps you use daily, and nobody will remember when the handover happened."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
