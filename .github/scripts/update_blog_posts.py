"""Write the newest fringebytetech.com articles into README.md.

Reads the site's Atom feed and replaces the text between the
BLOG-POST-LIST markers. Standard library only, so the workflow needs no
installs. Leaves README.md untouched if the feed can't be read or parsed.
"""

import datetime
import os
import pathlib
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

FEED_URL = os.environ.get("BLOG_FEED_URL", "https://fringebytetech.com/blog/feed.xml")
POST_COUNT = 4
README = pathlib.Path(__file__).resolve().parents[2] / "README.md"
ATOM = {"atom": "http://www.w3.org/2005/Atom"}
START = "<!-- BLOG-POST-LIST:START -->"
END = "<!-- BLOG-POST-LIST:END -->"


def fetch_posts() -> list[str]:
    request = urllib.request.Request(FEED_URL, headers={"User-Agent": "readme-blog-updater"})
    with urllib.request.urlopen(request, timeout=30) as response:
        feed = ET.fromstring(response.read())

    lines = []
    for entry in feed.findall("atom:entry", ATOM)[:POST_COUNT]:
        title = (entry.findtext("atom:title", "", ATOM) or "").strip()
        link = entry.find("atom:link[@rel='alternate']", ATOM)
        published = (entry.findtext("atom:published", "", ATOM) or "")[:10]
        if not title or link is None:
            continue
        date = datetime.date.fromisoformat(published).strftime("%d %b %Y") if published else ""
        safe_title = title.replace("[", "(").replace("]", ")")
        lines.append(f"- [{safe_title}]({link.get('href')})" + (f" · <sub>{date}</sub>" if date else ""))

    return lines


def main() -> int:
    try:
        posts = fetch_posts()
    except Exception as error:  # noqa: BLE001 — any network or XML problem: keep the old list
        print(f"Feed not read, README left as it is: {error}")
        return 0

    if not posts:
        print("Feed has no posts, README left as it is.")
        return 0

    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(text):
        print("Markers not found in README.md.")
        return 1

    updated = pattern.sub(lambda _: START + "\n" + "\n".join(posts) + "\n" + END, text)
    if updated != text:
        README.write_text(updated, encoding="utf-8")
        print(f"README.md updated with {len(posts)} posts.")
    else:
        print("Already up to date.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
