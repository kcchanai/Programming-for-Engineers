"""Render the portable ECE 160 student edition for GitHub Pages."""

import argparse
import posixpath
import re
import shutil
from copy import deepcopy
from dataclasses import dataclass
from html import escape
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit, urlunsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from lxml import html
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
NAMES = (
    "battery.html", "trace.html", "divider.html", "resistance.html", "route.html",
    None, "velocity.html", "reader.html", "motion.html", "force-check.html", "balance.html",
)
COMPANIONS = (
    "campus-rover.html", "campus-rover-memo.html", "rover.py", "check_rover.py", "ECE160-example-files.zip",
)
MD = MarkdownIt("commonmark").enable("table")
COURSE = "Programming for Engineers"
COLLEGE = "Kapiʻolani Community College"


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8", newline="\n")


def copy_file(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


def student_outcomes(source, chapters):
    statements = re.findall(r"^\*\*(.+?)\*\*$", source, re.M)
    if len(statements) != 4:
        raise ValueError("Expected four syllabus outcomes in the course map.")
    evidence = [
        ("Construct an algorithm", 5, "56-rover-lab-memo-and-independent-demonstration", "Write your own Rover loop and hand-trace a route that stops in the middle."),
        ("Translate mathematics", 3, "36-lab-connection-and-independent-demonstration", "Start with a target voltage, calculate the resistance you need, and check it in your original divider model."),
        ("Investigate a question", 9, "96-applied-lab-and-independent-demonstration", "Choose a motion question, predict what two datasets will show, and explain a test and repair."),
        ("Compile and debug a program", 6, "66-individual-build-record-and-transfer", "Compile the Python Rover, capture its diagnostic, repair and rebuild the program, then test the new bytecode."),
    ]
    parts = ["# Course learning outcomes", "These four outcomes come from the Fall 2027 ECE 160 syllabus. Each link leads to a task where you can demonstrate the skill independently."]
    for statement, (title, n, anchor, example) in zip(statements, evidence, strict=True):
        parts.extend([f"## {title}", statement, f"{example} [Chapter {n} independent task](chapters/{chapters[n-1].name}#{anchor})"])
    return "\n\n".join(parts)


def import_book(source):
    """Import only the materials intended for public student use."""
    chapters = sorted((source / "chapters").glob("[0-9][0-9]-*.md"))
    if len(chapters) != len(NAMES):
        raise ValueError("Expected the eleven chapter Markdown masters.")
    for chapter in chapters:
        copy_file(chapter, DOCS / "chapters" / chapter.name)
        pdf = f"ECE160-{chapter.stem}.pdf"
        copy_file(source / "Chapter PDFs" / pdf, DOCS / "Chapter PDFs" / pdf)
        text = chapter.read_text("utf8")
        for name in set(re.findall(r"\.\./figures/([\w-]+\.(?:svg|png))", text)):
            copy_file(source / "figures" / name, DOCS / "figures" / name)
    for name in COMPANIONS:
        copy_file(source / "labs" / name, DOCS / "labs" / name)
    for name in ("LICENSE.md", "LICENSE-CODE.txt", "ATTRIBUTIONS.md"):
        copy_file(source / name, DOCS / name)

    home = (source / "README.md").read_text("utf8")
    home = home.replace("Fall 2027 instructor review", "Fall 2027")
    home = home.replace("Start with the chapter PDF, a browser, a plain-text editor,",
                        "Start with the online chapter or its PDF, a plain-text editor,")
    home = home.replace("Open the [chapter 01 PDF]", "Open [chapter 01 online](chapters/01-source-to-first-run.md) or [download its PDF]")
    home = home.replace("Download one PDF for the chapter you are studying.",
                        "Read a chapter online or download its PDF for offline reading and NotebookLM.")
    # The public book supplies a student outcome map and its licensing sources.
    home = re.sub(r" The \[reusable chapter template\][^\n]+", "", home)
    home = re.sub(r" The \[verification record\][^\n]+", "", home)
    write(DOCS / "README.md", home)

    guide = (source / "NOTEBOOK-STUDY-GUIDE.md").read_text("utf8")
    student_sections = [s for s in re.split(r"(?=^## )", guide, flags=re.M)
                        if not s.startswith(("## Set up the chapter notebooks", "## Instructor's student-role pilot"))]
    guide = "".join(student_sections).rstrip() + "\n\n[Return to the book](README.md)"
    write(DOCS / "NOTEBOOK-STUDY-GUIDE.md", guide)
    write(DOCS / "OUTCOME-MAP.md", student_outcomes((source / "OUTCOME-MAP.md").read_text("utf8"), chapters))


def unpack_examples():
    """Offer the same files for a direct run, a single chapter, or the whole course."""
    with ZipFile(DOCS / "labs" / "ECE160-example-files.zip") as archive:
        # The downloadable originals stay standalone. The web copies also lead back to the book.
        for name in ("campus-rover.html", "campus-rover-memo.html"):
            source = archive.read("02/labs/" + name).decode("utf8")
            marker = "<body><main>"
            if source.count(marker) != 1:
                raise ValueError(f"Review the layout of {name} before inserting book navigation.")
            nav = ('<body><nav aria-label="Book navigation"><a href="../index.html#table-of-contents">← All chapters</a>'
                   ' · <a href="../chapters/02-tracing-rover-state.html">Chapter 2 Rover reading</a></nav><main>')
            write(DOCS / "labs" / name, source.replace(marker, nav))
        for n, primary in enumerate(NAMES, 1):
            number = f"{n:02}"
            prefix = number + "/"
            names = sorted(name for name in archive.namelist() if name.startswith(prefix) and not name.endswith("/"))
            if not names or (primary and prefix + primary not in names):
                raise ValueError(f"Missing examples for chapter {number}")
            with ZipFile(DOCS / "labs" / f"ECE160-{number}-examples.zip", "w") as subset:
                for name in names:
                    relative = PurePosixPath(name.removeprefix(prefix))
                    if relative.is_absolute() or ".." in relative.parts:
                        raise ValueError(f"Invalid archive path {relative}")
                    raw = archive.read(name)
                    entry = ZipInfo(relative.as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
                    entry.compress_type = ZIP_DEFLATED
                    subset.writestr(entry, raw)
                    if len(relative.parts) == 1 and relative.suffix in {".html", ".csv"}:
                        folder = DOCS / "examples" / number
                        folder.mkdir(parents=True, exist_ok=True)
                        (folder / relative.name).write_bytes(raw)


def slug(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def inner(el):
    return (escape(el.text or "") + "".join(html.tostring(child, encoding="unicode") for child in el))


def as_html(path):
    parts = urlsplit(path)
    if parts.scheme or parts.netloc or not parts.path.endswith(".md"):
        return path
    base = PurePosixPath(parts.path)
    target = "index.html" if base.name == "README.md" else base.with_suffix(".html").name
    return urlunsplit(("", "", (base.parent / target).as_posix(), parts.query, parts.fragment))


def render_markdown(path):
    root = html.fragment_fromstring(MD.render(path.read_text("utf8")), create_parent="div")
    for heading in root.xpath(".//h2 | .//h3"):
        heading.set("id", slug(heading.text_content()))
    for a in root.xpath(".//a[@href]"):
        a.set("href", as_html(a.get("href")))
    for img in root.xpath(".//img"):
        img.set("loading", "lazy")
        img.set("decoding", "async")
        para = img.xpath("ancestor::p[1]")[0]
        caption = para.getnext()
        if caption is not None and caption.tag == "p" and caption.text_content().startswith("Figure "):
            para.tag = "figure"
            caption.tag = "figcaption"
            para.append(caption)
    for table in root.xpath(".//table"):
        for th in table.xpath("thead//th"):
            th.set("scope", "col")
        wrapper = html.Element("div", {"class": "table-scroll", "role": "region", "aria-label": "Data table", "tabindex": "0"})
        table.addprevious(wrapper)
        wrapper.append(table)
    return root


def section(root, heading_id):
    heading = root.xpath(f"./h2[@id='{heading_id}']")[0]
    block = html.Element("section")
    block.append(deepcopy(heading))
    for item in heading.itersiblings():
        if item.tag == "h2":
            break
        block.append(deepcopy(item))
    return block


@dataclass
class Chapter:
    n: int
    stem: str
    title: str
    week: str
    time: str
    action: str

    @property
    def url(self):
        return f"chapters/{self.stem}.html"

    @property
    def pdf(self):
        return f"Chapter%20PDFs/ECE160-{self.stem}.pdf"


def read_catalog(home):
    rows = home.xpath(".//table/tbody/tr")
    chapters = []
    for n, row in enumerate(rows, 1):
        week, title, time, action, source = row.xpath("./td")
        path = PurePosixPath(source.xpath(".//a/@href")[0])
        chapters.append(Chapter(n, path.stem, title.text_content().split(" · ", 1)[1],
                                week.text_content(), time.text_content(), action.text_content()))
    if len(chapters) != len(NAMES):
        raise ValueError("The chapter count in the weekly contents has changed.")
    return chapters


def shell(title, description, main, parent="", current="", edition=""):
    def nav(label, href, key):
        flag = ' aria-current="page"' if key == current else ""
        return f'<a href="{parent}{href}"{flag}>{label}</a>'
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · ECE 160</title>
<meta name="description" content="{escape(description, quote=True)}">
<meta name="theme-color" content="#113e3d">
<link rel="stylesheet" href="{parent}assets/course.css">
<script src="{parent}assets/reader.js" defer></script>
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="mast"><div class="wrap mast-inner">
<a class="brand" href="{parent}index.html"><span class="brand-code">ECE 160</span><span class="brand-title">{COURSE}</span></a>
<nav aria-label="Main navigation">{nav("Chapters", "index.html#table-of-contents", "home")}{nav("Study guide", "getting-started.html", "study")}{nav("Rover lab", "labs/campus-rover.html", "lab")}</nav>
</div></header>
<main id="main" tabindex="-1">{main}</main>
<footer class="site-footer"><div class="wrap footer-inner"><div><strong>ECE 160</strong> · {COLLEGE}<small>Fall 2027 · Edition {escape(edition)}</small></div>
<nav aria-label="Book resources">{nav("Learning outcomes", "OUTCOME-MAP.html", "outcomes")}{nav("Notebook practice", "NOTEBOOK-STUDY-GUIDE.html", "notebook")}{nav("License and reuse", "LICENSE.html", "license")}{nav("Attributions", "ATTRIBUTIONS.html", "credits")}</nav></div></footer>
</body></html>"""


def chapter_page(ch, chapters, edition):
    path = DOCS / "chapters" / f"{ch.stem}.md"
    body = render_markdown(path)
    first = body.find("h1")
    metadata = first.getnext()
    top_nav = metadata.getnext()
    bottom_nav = body.xpath('./p[a[contains(@href,"index.html#table-of-contents")]]')[-1]
    if "Self-check" not in top_nav.text_content() or "Weekly contents" not in bottom_nav.text_content():
        raise ValueError(f"Review navigation changes in {path.name}")
    for item in [first, metadata, top_nav, bottom_nav]:
        body.remove(item)
    headings = body.xpath("./h2")
    toc = "".join(f'<li><a href="#{h.get("id")}">{escape(h.text_content())}</a></li>' for h in headings)
    if len(headings) != 7:
        raise ValueError(f"Unexpected section count in {path.name}")
    number = f"{ch.n:02}"
    zip_url = f"../labs/ECE160-{number}-examples.zip"
    program = NAMES[ch.n-1]
    if program:
        action = f'<a class="button small" href="../examples/{number}/{program}">Run the example <span aria-hidden="true">↗</span></a>'
    else:
        action = '<a class="button small" href="#62-build-a-known-working-version">Start the Python build</a>'
    quick = f'<div class="tools">{action}<a href="../{ch.pdf}">Chapter PDF</a><a href="{zip_url}" download>Chapter files (ZIP)</a><a href="{ch.stem}.md" download>Markdown</a></div>'
    week_label = "Weeks" if "–" in ch.week else "Week"
    hero = f'<div class="chapter-intro"><div class="wrap"><a class="back" href="../index.html#table-of-contents">← All chapters</a><p class="eyebrow">Chapter {number} <span> / </span> {week_label} {escape(ch.week)} <span> / </span> {escape(ch.time)}</p><h1>{escape(ch.title)}</h1>{quick}</div></div>'
    rail = f'<aside class="section-rail"><p class="rail-title">In this chapter</p><nav aria-label="Chapter sections"><ol>{toc}</ol></nav></aside>'
    mobile = f'<details class="section-mobile"><summary>In this chapter</summary><nav aria-label="Section links"><ol>{toc}</ol></nav></details>'
    prev = chapters[ch.n-2] if ch.n > 1 else None
    nxt = chapters[ch.n] if ch.n < len(chapters) else None
    def neighbor(c, label):
        if c is None:
            return '<a href="../index.html#table-of-contents"><small>Book navigation</small>All chapters</a>'
        return f'<a href="{c.stem}.html"><small>{label} · Chapter {c.n:02}</small>{escape(c.title)}</a>'
    adjacent = '<nav class="adjacent" aria-label="Neighboring chapters">' + neighbor(prev, "Previous") + neighbor(nxt, "Next") + "</nav>"
    page = hero + f'<div class="wrap reading-layout">{rail}<article class="prose">{mobile}{inner(body)}{adjacent}</article></div>'
    write(DOCS / ch.url, shell(ch.title, ch.action, page, "../", edition=edition))


def home_page(home, chapters, edition):
    first, second = chapters[:2]
    rows = []
    for ch in chapters:
        week_label = "Weeks" if "–" in ch.week else "Week"
        rows.append(f"""<li><a class="chapter-row" href="{ch.url}">
<span class="num">{ch.n:02}</span><span class="row-body"><strong>{escape(ch.title)}</strong><span>{escape(ch.action)}</span></span>
<span class="row-week">{week_label} {escape(ch.week)}</span><span class="arrow" aria-hidden="true">↗</span></a></li>""")
    topics = section(home, "find-a-concept-again").xpath(".//li/a")
    topic_links = "".join(html.tostring(link, encoding="unicode") for link in topics)
    figure = render_markdown(DOCS / "chapters" / (second.stem + ".md")).xpath("./figure//img")[0]
    figure_src = posixpath.normpath("chapters/" + figure.get("src"))
    main = f"""<div class="hero-band"><div class="wrap hero">
<div><p class="eyebrow">ECE 160 <span> / </span> {COLLEGE}</p>
<h1>Programming<br>for Engineers</h1>
<p class="lede">Start with a battery reading and a button. Learn to predict what a program will do, test it yourself, and build a tool someone else can use.</p>
<div class="actions"><a class="button" href="{first.url}">Start Chapter 1 <span aria-hidden="true">→</span></a><a class="text-action" href="#table-of-contents">Browse chapters <span aria-hidden="true">↓</span></a></div>
</div><figure class="cover"><div class="cover-head"><span>From Chapter 02</span><span>Campus Rover</span></div>
<h2>Can it take the next leg?</h2><img width="1344" height="824" src="{figure_src}" alt="{escape(figure.get("alt"), quote=True)}">
<figcaption><span>Leg costs are in percentage points.</span><a href="{second.url}#23-run-the-trace-reader">Trace the route <span aria-hidden="true">→</span></a></figcaption></figure>
</div></div>
<div class="wrap home-body"><section id="table-of-contents"><div class="section-title"><div><p class="eyebrow">Fall 2027 <span> / </span> 16 weeks</p><h2>Chapters</h2></div><a class="text-action" href="getting-started.html">How to use the book <span aria-hidden="true">→</span></a></div>
<ol class="chapter-list">{"".join(rows)}</ol></section>
<section class="home-resources"><h2>Study and lab materials</h2><div class="resources">
<a href="labs/ECE160-example-files.zip" download><strong>Download all example files ↓</strong><span>Browser programs, Python source, and sample data in one ZIP.</span></a>
<a href="labs/campus-rover.html"><strong>Open the Campus Rover lab →</strong><span>Predict a route and record what happens in the verification memo.</span></a>
<a href="NOTEBOOK-STUDY-GUIDE.html"><strong>Practice with a chapter notebook →</strong><span>Use the chapter PDF for optional practice, or work offline.</span></a>
</div></section>
<section class="home-topics" id="find-a-concept-again"><h2>Find a concept again</h2><div class="topics">{topic_links}</div></section></div>"""
    write(DOCS / "index.html", shell(COURSE, "An open introductory engineering programming textbook with eleven chapters, runnable examples and the Campus Rover lab.", main, current="home", edition=edition))


def guide_page(root, filename, title, label, key, edition):
    heading = root.find("h1")
    if heading is not None:
        root.remove(heading)
    main = f'<div class="wrap guide"><a class="back" href="index.html#table-of-contents">← All chapters</a><p class="eyebrow">ECE 160 <span> / </span> {label}</p><h1>{escape(title)}</h1><article class="prose">{inner(root)}</article></div>'
    write(DOCS / filename, shell(title, title + " for ECE 160 at " + COLLEGE + ".", main, current=key, edition=edition))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--import-from", type=Path, metavar="BOOK", help="update the public sources from the ECE 160 Open Textbook directory")
    args = cli.parse_args()
    if args.import_from:
        import_book(args.import_from.resolve())
    (DOCS / ".nojekyll").touch()
    unpack_examples()
    home = render_markdown(DOCS / "README.md")
    edition = re.search(r"Edition ([\d.]+)", home.find("p").text_content()).group(1)
    chapters = read_catalog(home)
    home_page(home, chapters, edition)
    for ch in chapters:
        chapter_page(ch, chapters, edition)
    guide = html.Element("div")
    for key in ("start-here-in-week-1", "study-a-chapter", "run-an-example", "study-and-lab-materials", "using-course-tools"):
        guide.append(section(home, key))
    guide_page(guide, "getting-started.html", "How to use the book", "Study guide", "study", edition)
    for stem, key, label in [
        ("NOTEBOOK-STUDY-GUIDE", "notebook", "Notebook practice"), ("OUTCOME-MAP", "outcomes", "Course outcomes"),
        ("LICENSE", "license", "Open licenses"), ("ATTRIBUTIONS", "credits", "Source notes"),
    ]:
        root = render_markdown(DOCS / (stem + ".md"))
        if stem == "ATTRIBUTIONS":
            fonts = html.fragment_fromstring(
                '<section><h2 id="website-typefaces">Website typefaces</h2><p>The website uses DM Sans and DM Serif Text. '
                'Their local font files are distributed under the SIL Open Font License. '
                '<a href="assets/type/dmsans-OFL.txt">DM Sans notice</a> · '
                '<a href="assets/type/dmseriftext-OFL.txt">DM Serif Text notice</a>.</p></section>')
            root.append(fonts)
        guide_page(root, stem + ".html", root.find("h1").text_content(), label, key, edition)
    print(f"Built {len(chapters)} chapter readers and supporting pages for edition {edition}.")


if __name__ == "__main__":
    main()
