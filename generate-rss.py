#!/usr/bin/env python3
"""Generate a small RSS feed from published blog post front matter."""

from datetime import date, datetime, time, timezone
from email.utils import format_datetime
from pathlib import Path
import re
import xml.etree.ElementTree as ET


SITE_URL = "https://fabi-online.de"
BLOG_DIR = Path("blog")
OUTPUT = Path("rss.xml")


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", text, re.DOTALL)
    if not match:
        return {}

    metadata = {}
    for line in match.group(1).splitlines():
        field = re.match(r"^(title|date|status):\s*(.*?)\s*$", line)
        if field:
            value = field.group(2)
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            metadata[field.group(1)] = value
    return metadata


posts = []
for path in BLOG_DIR.glob("*.md"):
    metadata = front_matter(path)
    if metadata.get("status") != "published":
        continue
    if not metadata.get("title") or not metadata.get("date"):
        raise ValueError(f"{path} needs a title and date in its front matter")
    posts.append((date.fromisoformat(metadata["date"]), metadata["title"], path))

posts.sort(key=lambda post: post[0], reverse=True)

rss = ET.Element("rss", version="2.0")
channel = ET.SubElement(rss, "channel")
ET.SubElement(channel, "title").text = "Fabian's Blog"
ET.SubElement(channel, "link").text = f"{SITE_URL}/blog/"
ET.SubElement(channel, "description").text = "Articles from Fabian's blog"
ET.SubElement(channel, "language").text = "en"

for post_date, title, path in posts:
    url = f"{SITE_URL}/blog/{path.name}.html"
    item = ET.SubElement(channel, "item")
    ET.SubElement(item, "title").text = title
    ET.SubElement(item, "link").text = url
    ET.SubElement(item, "guid", isPermaLink="true").text = url
    published = datetime.combine(post_date, time.min, timezone.utc)
    ET.SubElement(item, "pubDate").text = format_datetime(published, usegmt=True)

ET.indent(rss, space="  ")
ET.ElementTree(rss).write(OUTPUT, encoding="utf-8", xml_declaration=True)
print(f"Generated {OUTPUT} with {len(posts)} posts")
