#!/usr/bin/env python3

# Run this script with `make customize` right after cloning the repository.
# It sets up your specific font project by replacing template URLs and pinning dependencies.
# If `make customize` fails, check the "INITIALIZATION STEPS" section below to do it by hand.

from sh import git
import datetime
import re
import sys
from urllib.parse import quote
import subprocess
import requests

BASE_OWNER = "googlefonts"
BASE_REPONAME = "googlefonts-project-template"
DUMMY_URL = "https://yourname.github.io/your-font-repository-name"
LATEST_OFL = "https://raw.githubusercontent.com/googlefonts/googlefonts-project-template/main/OFL.txt"


def repo_url(owner, name):
    return f"https://github.com/{owner}/{name}"


def web_url(owner, name):
    return f"https://{owner}.github.io/{name}"


def lose(msg, e=None):
    print(msg)
    print("You will need to do the initialization steps manually.")
    print("Read scripts/customize.py for more instructions how to do this.")
    if e:
        print(
            "\nHere's an additional error message which may help diagnose the problem."
        )
        raise e
    sys.exit(1)


try:
    my_repo_url = git.remote("get-url", "origin")
except Exception as e:
    lose("Could not use git to find my own repository URL", e)

m = re.match(r"(?:https://github.com/|git@github.com:)(.*)/(.*)/?", str(my_repo_url))
if not m:
    lose(
        f"My git repository URL ({my_repo_url}) didn't look what I expected - are you hosting this on github?"
    )

owner, reponame = m[1], m[2]

if owner == BASE_OWNER and reponame == BASE_REPONAME:
    print("I am being run on the upstream repository; don't do that")
    sys.exit()

# INITIALIZATION STEPS

# We need to swap the template's URLs for your actual repository URLs.
# For example, the README points to pages in the template's `gh-pages` branch.
# We change those to point to your repository's pages.
# We also pin your Python dependencies to ensure builds stay reproducible.

readme = open("README.md").read()
ghpages_url = web_url(owner, reponame)
project_url = repo_url(owner, reponame)

print("Fixing URLs:", web_url(BASE_OWNER, BASE_REPONAME), "->", ghpages_url)

readme = readme.replace(web_url(BASE_OWNER, BASE_REPONAME), ghpages_url)
# Badges use URL-encoded links for shields.io. We update those too.
readme = readme.replace(
    quote(web_url(BASE_OWNER, BASE_REPONAME), safe=""),
    quote(web_url(owner, reponame), safe=""),
)

print("Fixing URLs:", DUMMY_URL, "->", ghpages_url)
readme = readme.replace(f"`{DUMMY_URL}`", ghpages_url)

with open("README.md", "w") as fh:
    fh.write(readme)

git.add("README.md")

# Fix the OFL (Open Font License)
# We fetch the latest OFL template and inject your project's copyright line.
year = datetime.date.today().year
title = reponame.title()
copyright = f"Copyright {year} The {title} Project Authors ({project_url})\n"
print("Fetching the latest OFL..")
ofl = requests.get(LATEST_OFL).text.splitlines()
print("Writing an OFL for you")
print(copyright)
with open("OFL.txt", "w") as fh:
    fh.write(copyright)
    fh.write("\n".join(ofl[1:]))

git.add("OFL.txt")

# Pin the dependencies
# This freezes exactly what you have installed so CI won't break on future package updates.
print("Pinning dependencies")
dependencies = subprocess.check_output(["pip", "freeze"])
with open("requirements.txt", "wb") as dependency_file:
    dependency_file.write(dependencies)
git.add("requirements.txt")

# Did anything change? Commit and push if we modified files.
result = git.status("--porcelain")
if any(line.startswith("M ") for line in result.splitlines()):
    git.commit("-m", "Customize repository")

    print("Pushing changes to GitHub")
    git.push()
else:
    print("Nothing changed, no need to push")
