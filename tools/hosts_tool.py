# -*- coding: utf-8 -*-
"""Adds / removes Teacher Lin's optional focus block in the Windows hosts file.
Must run elevated. Only ever touches the lines between its own two markers."""
import os
import sys

HOSTS = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "drivers", "etc", "hosts")
BEGIN = "# >>> LIN-LAOSHI-FOCUS (safe to delete this block)"
END = "# <<< LIN-LAOSHI-FOCUS"


def strip(text):
    out, skip = [], False
    for line in text.splitlines():
        if line.strip().startswith("# >>> LIN-LAOSHI-FOCUS"):
            skip = True
            continue
        if line.strip().startswith("# <<< LIN-LAOSHI-FOCUS"):
            skip = False
            continue
        if not skip:
            out.append(line)
    return "\n".join(out).rstrip() + "\n"


def main():
    action = sys.argv[1] if len(sys.argv) > 1 else "remove"
    sites = sys.argv[2] if len(sys.argv) > 2 else ""
    with open(HOSTS, encoding="utf-8", errors="ignore") as f:
        text = strip(f.read())
    if action == "add":
        names = []
        for s in sites.replace(";", ",").split(","):
            s = s.strip().lower().replace("https://", "").replace("http://", "").strip("/")
            if s and all(c.isalnum() or c in ".-" for c in s):
                names += [s] if s.startswith("www.") else [s, "www." + s]
        if names:
            text += "\n" + BEGIN + "\n" + "\n".join("127.0.0.1 " + n for n in names) + "\n" + END + "\n"
    with open(HOSTS, "w", encoding="utf-8") as f:
        f.write(text)
    os.system("ipconfig /flushdns >nul 2>&1")


if __name__ == "__main__":
    main()
