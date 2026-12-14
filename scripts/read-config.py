#!/usr/bin/env python3
# Parses `sources/config.yaml` without using external YAML libraries like PyYAML.
# Why a bad parser? When this runs early in the build process, we aren't in a virtual environment yet,
# so we rely strictly on the standard library to guarantee execution anywhere.
import argparse
import re
import sys
import os

parser = argparse.ArgumentParser()
group = parser.add_mutually_exclusive_group(required=True)
group.add_argument(
    "--sources", action="store_true", help="Print the list of source files."
)
group.add_argument("--family", action="store_true", help="Print the font family name.")
args = parser.parse_args()

with open(os.path.join("sources", "config.yaml")) as config:
    data = config.read()

if args.family:
    m = re.search(r"(?m)^familyName: (.*)", data)
    if m:
        print(m[1])
        sys.exit(0)
    else:
        print("Could not determine family name from config file!")
        sys.exit(1)

# A barebones state machine to parse a simple YAML list under `sources:`
toggle = False
sources = []
for line in data.splitlines():
    if re.match("^sources:", line):
        toggle = True
        continue
    if toggle:
        m = re.match(r"^\s*-\s*(.*)", line)
        if m:
            sources.append("sources/" + m[1])
        else:
            # We hit a line that isn't part of the list. Stop reading list items.
            toggle = False

if sources:
    print(" ".join(sources))
    sys.exit(0)
else:
    print("Could not determine sources from config file!")
    sys.exit(1)
