import re
from datetime import date
from html import escape
from pathlib import PurePosixPath

from mkdocs.utils import get_relative_url


def potd_date(page):
    try:
        return date.fromisoformat(str(page.meta.get("potd_date")))
    except ValueError:
        return None


def page_url(target, current):
    return escape(get_relative_url(target.url, current.url))


def on_env(env, files, **kwargs):
    home = None
    problems = []
    for file in files.documentation_pages():
        page = file.page
        if page is None or page.content is None:
            continue
        if page.is_homepage:
            home = page
            continue
        number = re.match(r"[0-9]+", PurePosixPath(file.src_uri).stem)
        if number:
            day = potd_date(page)
            date_order = -day.toordinal() if day else 0
            problems.append((date_order, int(number[0]), file.src_uri, number[0], day, page))

    problems.sort()
    if home is not None:
        entries = []
        for _, _, _, number, day, page in problems:
            date_label = f' <time datetime="{day}">{day}</time>' if day else ""
            entries.append(f'<li><a href="{page_url(page, home)}">{number}</a>{date_label}</li>')
        home.content += "\n<ul>\n" + "\n".join(entries) + "\n</ul>" if entries else "<p>No problems yet.</p>"

    footer_links = []
    for _, _, _, number, _, page in problems:
        numbered_prefix = rf"^(?:leetcode\s+)?{number}(?:\s*[.\-–—:]\s*|\s+|$)"
        title = re.sub(numbered_prefix, "", page.title or "", flags=re.IGNORECASE).strip()
        footer_links.append({"url": page.url, "title": f"{number}. {title}" if title else number})

    env.globals["problem_navigation"] = {
        page.file.src_uri: {
            "previous": footer_links[index - 1] if index > 0 else None,
            "next": footer_links[index + 1] if index + 1 < len(footer_links) else None,
        }
        for index, (_, _, _, _, _, page) in enumerate(problems)
    }
