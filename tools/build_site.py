"""Render the portable ECE 160 student edition for GitHub Pages."""

import argparse
import json
import posixpath
import re
import shutil
from copy import deepcopy
from dataclasses import dataclass
from html import escape
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit, urlunsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from lxml import html
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SITE = ROOT / "site"
UNITS = (
    ("first-programs", "First programs and calculations", 1, 3),
    ("rover", "Decisions, loops and the Python Rover", 4, 8),
    ("motion", "Functions and motion data", 9, 12),
    ("project", "Design, revision and handoff", 13, 16),
)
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


def unpack_examples(chapters, weeks):
    """Offer the same files for a direct run, a single chapter, or the whole course."""
    with ZipFile(DOCS / "labs" / "ECE160-example-files.zip") as archive:
        # The downloadable originals stay standalone. The web copies also lead back to the book.
        for name in ("campus-rover.html", "campus-rover-memo.html"):
            source = archive.read("02/labs/" + name).decode("utf8")
            source = source.replace("</head>", '<link rel="stylesheet" href="../assets/example.css">\n</head>')
            marker = "<body><main>"
            if source.count(marker) != 1:
                raise ValueError(f"Review the layout of {name} before inserting book navigation.")
            nav = ('<body><nav aria-label="Book navigation"><a href="../index.html#table-of-contents">← All chapters</a>'
                   ' · <a href="../chapters/02-tracing-rover-state.html">Chapter 2 Rover reading</a>'
                   ' · <a href="index.html#rover">Weekly labs</a> · <a href="lab-notes.html">Lab notes</a></nav><main>')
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
                        if relative.suffix == ".csv":
                            (folder / relative.name).write_bytes(raw)
                            continue
                        # Only the online viewer has return links. Students download the exact source from the ZIP.
                        program = raw.decode("utf8")
                        if program.count("<main>") != 1:
                            raise ValueError(f"Missing example landmark in {name}")
                        related = " · ".join(
                            f'<a href="../../{week.url}">Week {week.week}</a>'
                            for week in weeks if week.chapter == n
                        )
                        nav = (f'<link rel="stylesheet" href="../../assets/example.css">\n'
                               f'<nav aria-label="Book navigation"><a href="../../{chapters[n-1].url}">← Chapter {n}</a>'
                               f' · {related} · <a href="../../labs/ECE160-{number}-examples.zip" download>Starter files (ZIP)</a></nav>\n')
                        write(folder / relative.name, program.replace("<main>", nav + "<main>"))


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
        headings = table.xpath("thead//th")
        for th in headings:
            th.set("scope", "col")
        # The home catalog feeds the chapter directory, so its cell text stays unadorned.
        if len(headings) > 2 and path.name != "README.md":
            table.set("class", "record-table")
            for row in table.xpath("tbody/tr"):
                for th, td in zip(headings, row.xpath("./td"), strict=True):
                    label = html.Element("span", {"class": "cell-heading", "aria-hidden": "true"})
                    label.text = th.text_content()
                    label.tail = td.text
                    td.text = None
                    td.insert(0, label)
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
    body: html.HtmlElement

    @property
    def headings(self):
        return self.body.xpath("./h2")

    @property
    def url(self):
        return f"chapters/{self.stem}.html"

    @property
    def pdf(self):
        return f"Chapter%20PDFs/ECE160-{self.stem}.pdf"

    def section_url(self, number):
        return f"{self.url}#{self.headings[number - 1].get('id')}"


@dataclass
class Week:
    week: int
    chapter: int
    sections: list
    title: str
    goal: str
    analyze: str
    evaluate: str
    create: str
    hint: str
    keep: str

    @property
    def url(self):
        return f"labs/week-{self.week:02}.html"


def read_catalog(home):
    rows = home.xpath(".//table/tbody/tr")
    chapters = []
    for n, row in enumerate(rows, 1):
        week, title, time, action, source = row.xpath("./td")
        path = PurePosixPath(source.xpath(".//a/@href")[0])
        body = render_markdown(DOCS / "chapters" / path.with_suffix(".md").name)
        headings = body.xpath("./h2")
        if [h.text_content().split()[0] for h in headings] != [f"{n}.{i}" for i in range(1, 8)]:
            raise ValueError(f"Check the numbered sections in {path.name}")
        chapters.append(Chapter(n, path.stem, title.text_content().split(" · ", 1)[1],
                                week.text_content(), time.text_content(), action.text_content(), body))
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
<nav aria-label="Main navigation">{nav("Chapters", "index.html#table-of-contents", "home")}{nav("Weekly labs", "labs/index.html", "weekly")}{nav("Lab notes", "labs/lab-notes.html", "notes")}{nav("Study guide", "getting-started.html", "study")}{nav("Rover lab", "labs/campus-rover.html", "lab")}</nav>
</div></header>
<main id="main" tabindex="-1">{main}</main>
<footer class="site-footer"><div class="wrap footer-inner"><div><strong>ECE 160</strong> · {COLLEGE}<small>Fall 2027 · Edition {escape(edition)}</small></div>
<nav aria-label="Book resources">{nav("Topic index", "topics.html", "topics")}{nav("Learning outcomes", "OUTCOME-MAP.html", "outcomes")}{nav("Notebook practice", "NOTEBOOK-STUDY-GUIDE.html", "notebook")}{nav("License and reuse", "LICENSE.html", "license")}{nav("Attributions", "ATTRIBUTIONS.html", "credits")}</nav></div></footer>
</body></html>"""


def prediction_field(number, field):
    name = f"prediction-{number}"
    attributes = f'id="{name}" data-retry="{escape(field["retry"])}" required'
    label = escape(field["label"])
    if "unit" in field:
        label += f' ({escape(field["unit"])})'
    if "options" in field:
        options = "".join(f"<option>{escape(value)}</option>" for value in field["options"])
        control = f'<select {attributes}><option value="">Choose…</option>{options}</select>'
    else:
        keyboard = 'data-signed' if field.get("signed") else 'inputmode="decimal"'
        control = f'<input type="text" {attributes} {keyboard} maxlength="32" spellcheck="false">'
    return f'<div><label for="{name}">{label}</label>{control}</div>'


def add_self_check(ch, check):
    """Reuse the original question and feedback, including when scripts are disabled."""
    heading = ch.headings[4]
    question = heading.getnext()
    result = question.getnext()
    if (not question.text_content().startswith("Self-check.") or
            not result.text_content().startswith("Check your result.") or result.getnext() != ch.headings[5]):
        raise ValueError(f"Review the practice section in {ch.stem}")

    cases = check["cases"]
    fields = check["fields"]
    if len(cases) < 2 or not fields:
        raise ValueError(f"Missing cases or prediction fields for {ch.stem}")
    prompts, solutions = [], []
    for index, case in enumerate(cases):
        for field, answer in zip(fields, case["answers"], strict=True):
            if "options" in field:
                if answer not in field["options"]:
                    raise ValueError(f"Unavailable prediction for {ch.stem}: {answer}")
            elif type(answer) not in (int, float):
                raise ValueError(f"Expected a numeric prediction for {ch.stem}: {answer}")
        hidden = " hidden" if index else ""
        if index == 0:
            prompt = inner(question)
            workings = f'<p>{MD.renderInline(case["step"])}</p><p>{inner(result)}</p>'
        else:
            prompt = f'<strong>Self-check.</strong> {MD.renderInline(case["prompt"])}'
            workings = f'<p>{MD.renderInline(case["solution"])}</p>'
        sample = f'<samp>{escape(case["sample"])}</samp>' if "sample" in case else ""
        prompts.append(f'<div class="practice-question"{hidden}><p>{prompt}</p>{sample}</div>')
        answers = escape(json.dumps(case["answers"], ensure_ascii=False))
        solutions.append(f'<div data-answers="{answers}"{hidden}>{workings}</div>')

    options = "".join(f'<option>{escape(case["label"])}</option>' for case in cases)
    controls = "".join(prediction_field(i, field) for i, field in enumerate(fields, 1))
    review = ch.headings[1 if ch.n in (1, 6) else 2]
    block = f"""<section id="self-check" class="practice" aria-labelledby="{heading.get('id')}">
<div class="practice-setup"><span class="eyebrow">Ungraded</span>
<label hidden>{escape(check["control"])} <select class="case-picker" autocomplete="off">{options}</select></label></div>
<div class="practice-prompts" aria-live="polite">{"".join(prompts)}</div>
<form hidden autocomplete="off" novalidate>
<div class="predictions">{controls}</div>
<div class="practice-actions"><button type="submit" class="button small">Check prediction</button>
<button type="button" class="retry" hidden>Try again</button></div>
<p id="practice-feedback" class="feedback" role="status" aria-atomic="true"></p>
</form>
<details class="hint"><summary>Get a hint</summary><p>{MD.renderInline(check["hint"])}</p>
<p><a href="#{review.get("id")}">Review {escape(review.text_content())}</a></p></details>
<details class="solution"><summary>Worked solution</summary>{"".join(solutions)}</details>
<p class="reflect"><strong>Explain it.</strong> {MD.renderInline(check["reflect"])}</p>
</section>"""
    ch.body.remove(question)
    ch.body.remove(result)
    heading.addnext(html.fragment_fromstring(block))


def chapter_page(ch, chapters, weeks, edition, check):
    path = DOCS / "chapters" / f"{ch.stem}.md"
    body = ch.body
    first = body.find("h1")
    metadata = first.getnext()
    top_nav = metadata.getnext()
    bottom_nav = body.xpath('./p[a[contains(@href,"index.html#table-of-contents")]]')[-1]
    if "Self-check" not in top_nav.text_content() or "Weekly contents" not in bottom_nav.text_content():
        raise ValueError(f"Review navigation changes in {path.name}")
    for item in [first, metadata, top_nav, bottom_nav]:
        body.remove(item)
    headings = ch.headings
    add_self_check(ch, check)
    toc = "".join(f'<li><a href="#{h.get("id")}">{escape(h.text_content())}</a></li>' for h in headings)
    number = f"{ch.n:02}"
    week_links = "".join(
        f'<a href="../{w.url}">Week {w.week} · {escape(w.title)}</a>'
        for w in weeks if w.chapter == ch.n
    )
    related = f'<nav aria-label="Related weekly work" class="related-weeks">{week_links}</nav>'
    headings[5].addnext(html.fragment_fromstring(f'<div class="related-weeks">{week_links}</div>'))
    zip_url = f"../labs/ECE160-{number}-examples.zip"
    program = NAMES[ch.n-1]
    if program:
        action = f'<a class="button small" href="../examples/{number}/{program}">Run the example <span aria-hidden="true">↗</span></a>'
    else:
        action = '<a class="button small" href="#62-build-a-known-working-version">Start the Python build</a>'
    quick = f'<div class="tools">{action}<a href="#self-check">Try a self-check</a><a href="../{ch.pdf}">Chapter PDF</a><a href="{zip_url}" download>Chapter files (ZIP)</a><a href="{ch.stem}.md" download>Markdown</a></div>'
    week_label = "Weeks" if "–" in ch.week else "Week"
    hero = f'<div class="chapter-intro"><div class="wrap"><a class="back" href="../index.html#table-of-contents">← All chapters</a><p class="eyebrow">Chapter {number} <span> / </span> {week_label} {escape(ch.week)} <span> / </span> {escape(ch.time)}</p><h1>{escape(ch.title)}</h1>{quick}</div></div>'
    rail = f'<aside class="section-rail"><p class="rail-title">In this chapter</p><nav aria-label="Chapter sections"><ol>{toc}</ol></nav><p class="rail-title">Weekly work</p>{related}</aside>'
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


def home_page(home, chapters, weeks, edition):
    first, second = chapters[:2]
    rows = []
    for ch in chapters:
        week_label = "Weeks" if "–" in ch.week else "Week"
        rows.append(f"""<li><a class="chapter-row" href="{ch.url}">
<span class="num">{ch.n:02}</span><span class="row-body"><strong>{escape(ch.title)}</strong><span>{escape(ch.action)}</span></span>
<span class="row-week">{week_label} {escape(ch.week)}</span><span class="arrow" aria-hidden="true">↗</span></a></li>""")
    groups = []
    for anchor, name, start, end in UNITS:
        chapter_numbers = {w.chapter for w in weeks if start <= w.week <= end}
        items = "".join(rows[n - 1] for n in sorted(chapter_numbers))
        groups.append(f'<section class="unit" id="{anchor}"><div class="unit-heading"><h3>{escape(name)}</h3>'
                      f'<a href="labs/index.html#{anchor}">Weeks {start}–{end} activities →</a></div>'
                      f'<ol class="chapter-list">{items}</ol></section>')
    topics = section(home, "find-a-concept-again").xpath(".//li//a")
    if not topics:
        raise ValueError("Empty concept index. Check the topic links in README.md.")
    topic_links = "".join(html.tostring(link, encoding="unicode") for link in topics)
    figure = second.body.xpath("./figure//img")[0]
    figure_src = posixpath.normpath("chapters/" + figure.get("src"))
    main = f"""<div class="hero-band"><div class="wrap hero">
<div><p class="eyebrow">ECE 160 <span> / </span> {COLLEGE}</p>
<h1>Programming<br>for Engineers</h1>
<p class="lede">Start with a battery reading and a button. Learn to predict what a program will do, test it yourself, and build a tool someone else can use.</p>
<div class="actions"><a class="button" href="{first.url}">Start Chapter 1 <span aria-hidden="true">→</span></a><a class="text-action" href="labs/index.html">Find your week <span aria-hidden="true">→</span></a></div>
</div><figure class="cover"><div class="cover-head"><span>From Chapter 02</span><span>Campus Rover</span></div>
<h2>Can it take the next leg?</h2><img width="1344" height="824" src="{figure_src}" alt="{escape(figure.get("alt"), quote=True)}">
<figcaption><span>Leg costs are in percentage points.</span><a href="{second.url}#23-run-the-trace-reader">Trace the route <span aria-hidden="true">→</span></a></figcaption></figure>
</div></div>
<div class="wrap home-body"><section id="table-of-contents"><div class="section-title"><div><p class="eyebrow">Fall 2027 <span> / </span> 16 weeks</p><h2>Chapters</h2></div><a class="text-action" href="getting-started.html">How to use the book <span aria-hidden="true">→</span></a></div>
{"".join(groups)}</section>
<section class="home-resources"><h2>Study and lab materials</h2><div class="resources">
<a href="labs/ECE160-example-files.zip" download><strong>Download all example files ↓</strong><span>Browser programs, Python source, and sample data in one ZIP.</span></a>
<a href="labs/campus-rover.html"><strong>Open the Campus Rover lab →</strong><span>Predict a route and record what happens in the verification memo.</span></a>
<a href="NOTEBOOK-STUDY-GUIDE.html"><strong>Practice with a chapter notebook →</strong><span>Use the chapter PDF for optional practice, or work offline.</span></a>
</div></section>
<section class="home-topics" id="find-a-concept-again"><div class="unit-heading"><h2>Find a concept again</h2><a href="topics.html">Full topic index →</a></div><div class="topics">{topic_links}</div></section></div>"""
    write(DOCS / "index.html", shell(COURSE, "An open introductory engineering programming textbook with eleven chapters, runnable examples and the Campus Rover lab.", main, current="home", edition=edition))


def read_weeks(chapters):
    weeks = [Week(**row) for row in json.loads((SITE / "weeks.json").read_text("utf8"))]
    if [w.week for w in weeks] != list(range(1, 17)):
        raise ValueError("The weekly guide needs one entry for each week in semester order.")
    for ch in chapters:
        bounds = [int(s) for s in ch.week.split("–")]
        assigned = [w.week for w in weeks if w.chapter == ch.n]
        if assigned != list(range(bounds[0], bounds[-1] + 1)):
            raise ValueError(f"Weekly work differs from the chapter calendar for chapter {ch.n}")
    return weeks


def weekly_index(chapters, weeks, edition):
    jump_links = []
    groups = []
    for anchor, name, start, end in UNITS:
        jump_links.append(f'<a href="#{anchor}">Weeks {start}–{end}</a>')
        rows = []
        for w in weeks[start-1:end]:
            ch = chapters[w.chapter-1]
            rows.append(f'<li><a class="week-link" href="../{w.url}"><span>Week {w.week}</span>'
                        f'<strong>{escape(w.title)}</strong></a><a class="chapter-reference" '
                        f'href="../{ch.section_url(w.sections[0])}">Chapter {ch.n} reading</a></li>')
        groups.append(f'<section id="{anchor}" class="week-group"><h2>{escape(name)}</h2>'
                      f'<ol class="week-list">{"".join(rows)}</ol></section>')
    body = f"""<div class="wrap weekly">
<p class="eyebrow">ECE 160 <span> / </span> Fall 2027</p><h1>Weekly labs and projects</h1>
<p class="lede">Choose your week to find the reading, files and a first test. Lamakū lists the due dates, individual work and what to submit.</p>
<nav aria-label="Jump to weeks" class="week-jumps">{"".join(jump_links)}</nav>
{"".join(groups)}
<p class="download-row"><a href="lab-notes.html">See two examples of lab notes</a> · <a download href="ECE160-example-files.zip">Download all example files (ZIP)</a></p></div>"""
    write(DOCS / "labs/index.html", shell("Weekly labs and projects", "Readings, starters and independent practice for all 16 weeks of ECE 160.", body, "../", "weekly", edition))


def lab_resources(w, ch):
    number = f"{ch.n:02}"
    links = []

    def resource(url, label, download=False):
        attr = " download" if download else ""
        links.append(f'<li><a href="{url}"{attr}>{label}</a></li>')

    if w.week in (2, 5, 6):
        resource("campus-rover.html", "Try the Rover lab")
        resource("campus-rover-memo.html", "Open the Rover memo")
    if w.week in (7, 8):
        resource("ECE160-06-examples.zip", "Download both Python files (ZIP)", True)
        resource("rover.py", "Save rover.py", True)
        resource("check_rover.py", "Save check_rover.py", True)
    else:
        if w.week != 5:
            label = "Open the example"
            if w.week == 4:
                label = "Compare the guarded example"
            if w.week >= 13:
                label = "Try the cart example"
            resource(f"../examples/{number}/{NAMES[ch.n-1]}", label)
        if w.week == 10:
            resource("../examples/08/cart.csv", "Save cart.csv", True)
            resource("../examples/08/missing.csv", "Save missing.csv", True)
        if w.week in (15, 16):
            resource("../examples/11/quick-start.html", "Try the sample quick-start")
        resource(f"ECE160-{number}-examples.zip", f"Chapter {ch.n} files (ZIP)", True)
    resource(f"../{ch.pdf}", f"Chapter {ch.n} PDF")
    return "".join(links)


def related_experiment(week, ch):
    if week == 3:
        return """<details class="extension"><summary>Try a circuit from ECE 211 · What if the sensor changes the reading?</summary>
<p>In a practice copy of the divider program, set the supply to 12 V, the upper resistance to 6 kΩ and the lower resistance to 6000 Ω. Predict the midpoint voltage. Save and run your copy.</p>
<p>Now connect a 3 kΩ sensor across the lower resistor on paper. The sensor gives current a second path. Together the two paths act like one resistance of (6 × 3) ÷ (6 + 3) = 2 kΩ. Keep the upper input at 6 kΩ and change only the lower input to 2000 Ω. Predict the new reading, then run the program again.</p>
<figure><a href="../assets/divider-under-load.png"><img loading="lazy" width="2000" height="910" src="../assets/divider-under-load.png" alt="Two 6 kΩ resistors divide 12 V in half. A 3 kΩ sensor across the lower resistor reduces the midpoint from 6 V to 3 V."></a>
<figcaption>At the same supply voltage, the midpoint changes from 6 V to 3 V. Which physical change did the new input represent? <a href="../ATTRIBUTIONS.html#ece-211-materials">Figure credit</a> · <a href="https://kcchanai.github.io/Basic-Circuit-Analysis/labs/03-loaded-divider.html">ECE 211 divider lab</a></figcaption></figure></details>"""
    if week in (7, 8):
        # Share the chapter's terminal commands, with a separate Copy button for each step.
        build, = ch.body.xpath('.//pre/code[@class="language-sh" and contains(., "compileall")]')
        version, compile_source, run = build.text_content().strip().splitlines()
        return f"""<details class="build-steps"><summary>Python commands for a practice run</summary>
<p>Open a terminal in the folder with both Python files. Use the same Python 3 command throughout. If your setup uses <code>python3</code> or <code>py -3</code>, substitute it for <code>python</code> in each line.</p>
<p>Check your version.</p><pre><code>{escape(version)}</code></pre>
<p>Save your source and build fresh bytecode.</p><pre><code>{escape(compile_source)}</code></pre>
<p>If the build reports an error, save the message, fix the source and build again. An earlier bytecode file may still be there. After a successful build, predict the result, then run this route.</p>
<pre><code>{escape(run)}</code></pre>
<p>Use the same build to check the test cases.</p><pre><code>python check_rover.py</code></pre>
<p><a href="../{ch.section_url(2)}">See the folder setup and expected output in 6.2</a></p></details>"""
    if week == 12:
        return """<details class="extension"><summary>Try a timing example from ECE 211</summary>
<p>A circuit starts charging at 1.00 milliseconds. A cursor reaches the target voltage at 3.20 milliseconds. A lab partner says the change took 3.20 milliseconds. Which two clock readings do you need?</p>
<p>Subtracting the start gives 2.20 milliseconds of elapsed time. The same check works for a moving cart. Shift all its timestamps forward by one second. Predict what should happen to the reported velocity and try it. <a href="https://kcchanai.github.io/Basic-Circuit-Analysis/labs/report-guide.html#two-examples-of-report-evidence">ECE 211 timing example</a></p></details>"""
    return ""


def week_page(w, chapters, weeks, edition):
    ch = chapters[w.chapter-1]
    reading = "".join(
        f'<li><a href="../{ch.section_url(i)}">{escape(ch.headings[i-1].text_content())}</a></li>'
        for i in w.sections
    )
    steps = "".join(f'<li><strong>{verb}.</strong> {MD.renderInline(text)}</li>'
                    for verb, text in [("Analyze", w.analyze), ("Evaluate", w.evaluate), ("Create", w.create)])
    previous = weeks[w.week-2] if w.week > 1 else None
    following = weeks[w.week] if w.week < len(weeks) else None

    def neighbor(other, label):
        if other is None:
            return '<a href="index.html"><small>Semester guide</small>All 16 weeks</a>'
        return f'<a href="../{other.url}"><small>{label} · Week {other.week}</small>{escape(other.title)}</a>'

    page = f"""<div class="chapter-intro"><div class="wrap">
<a class="back" href="index.html">← Weekly labs and projects</a>
<p class="eyebrow">Week {w.week} <span> / </span> Chapter {ch.n}</p>
<h1>{escape(w.title)}</h1><p class="purpose">{MD.renderInline(w.goal)}</p></div></div>
<div class="wrap work-layout">
<aside class="work-links"><h2>Read first</h2><ul>{reading}</ul>
<h2>Files and examples</h2><ul>{lab_resources(w, ch)}</ul></aside>
<article class="prose work-steps"><h2>Try it yourself</h2><ol>{steps}</ol>
<details class="hint"><summary>Show a hint</summary><p>{MD.renderInline(w.hint)}</p></details>
<h2>Evidence to keep</h2><p>{MD.renderInline(w.keep)}</p>
<p><a href="../{ch.section_url(6)}">Full Chapter {ch.n} task</a> · <a href="lab-notes.html">How to record a test</a> · <a href="lab-notes.txt" download>Blank notes (TXT)</a></p>
{related_experiment(w.week, ch)}
<details class="thinking"><summary>Why analyze, evaluate and create?</summary>
<p>Analyzing a program helps you find the decision that matters. Evaluating it means choosing evidence that could change your mind. Creating a new case tells you how much you can do on your own. You can go back to a simpler step whenever it helps.</p>
<figure><a href="../assets/blooms-taxonomy.png"><img loading="lazy" src="../assets/blooms-taxonomy.png" width="1199" height="1312" alt="Bloom’s revised taxonomy groups Analyze, Evaluate and Create above Remember, Understand and Apply."></a>
<figcaption><a href="lab-notes.html#six-levels-in-the-rover-lab">All six levels in text with Rover examples</a> · <a href="../ATTRIBUTIONS.html#ece-211-materials">Figure credit</a></figcaption></figure></details>
<p class="assignment-note">Check Lamakū for submission directions and the help allowed on individual work.</p>
<nav class="adjacent" aria-label="Week navigation">{neighbor(previous,"Previous")}{neighbor(following,"Next")}</nav>
</article></div>"""
    write(DOCS / w.url, shell(f"Week {w.week} · {w.title}", w.goal, page, "../", "weekly", edition))


def topics_page(chapters, edition):
    topics = json.loads((SITE / "topics.json").read_text("utf8"))
    groups = []
    covered = set()
    for group, entries in topics.items():
        links = []
        for label, section_number in entries:
            chapter, number = map(int, section_number.split("."))
            target = chapters[chapter-1].section_url(number)
            links.append(f'<li><a href="{target}">{escape(label)} <span>§{section_number}</span></a></li>')
            covered.add(chapter)
        groups.append(f'<section><h2>{escape(group)}</h2><ul>{"".join(links)}</ul></section>')
    if covered != {ch.n for ch in chapters}:
        raise ValueError("Every chapter must be reachable from the topic index.")
    page = f"""<div class="wrap weekly"><p class="eyebrow">ECE 160 <span> / </span> Study guide</p>
<h1>Topic index</h1><p>Choose a concept to go straight to its numbered section. Use Find in your browser to look for a word or an error you remember.</p>
<div class="topic-directory">{"".join(groups)}</div></div>"""
    write(DOCS / "topics.html", shell("Topic index", "Find a programming concept by topic or chapter section.", page, current="topics", edition=edition))


def check_pages():
    """Check local links and fragment targets before a release is pushed."""
    headings = {}
    references = []
    for path in DOCS.rglob("*.html"):
        doc = html.fromstring(path.read_text("utf8"))
        identifiers = doc.xpath("//*[@id]/@id")
        if len(set(identifiers)) != len(identifiers):
            raise ValueError(f"Duplicate element ID in {path.name}")
        headings[path] = set(identifiers)
        if doc.xpath("//img[not(normalize-space(@alt))]"):
            raise ValueError(f"Missing figure description in {path.name}")
        for href in doc.xpath("//a/@href | //link/@href | //img/@src | //script/@src"):
            parts = urlsplit(href)
            if parts.scheme or parts.netloc:
                continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if parts.path.startswith("/") or not target.is_relative_to(DOCS) or not target.is_file():
                raise ValueError(f"Missing local resource in {path.name}: {href}")
            if parts.fragment:
                references.append((path, target, unquote(parts.fragment)))
    for path, target, anchor in references:
        if anchor not in headings.get(target, set()):
            raise ValueError(f"Broken section link from {path.name} to {target.name}#{anchor}")
    print(f"Checked {len(headings)} HTML pages and {len(references)} fragment links.")


def guide_page(root, filename, title, label, key, edition):
    parent = "../" if "/" in filename else ""
    heading = root.find("h1")
    if heading is not None:
        root.remove(heading)
    main = f'<div class="wrap guide"><a class="back" href="{parent}index.html#table-of-contents">← All chapters</a><p class="eyebrow">ECE 160 <span> / </span> {label}</p><h1>{escape(title)}</h1><article class="prose">{inner(root)}</article></div>'
    write(DOCS / filename, shell(title, title + " for ECE 160 at " + COLLEGE + ".", main, parent, key, edition))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--import-from", type=Path, metavar="BOOK", help="update the public sources from the ECE 160 Open Textbook directory")
    args = cli.parse_args()
    if args.import_from:
        import_book(args.import_from.resolve())
    (DOCS / ".nojekyll").touch()
    home = render_markdown(DOCS / "README.md")
    edition = re.search(r"Edition ([\d.]+)", home.find("p").text_content()).group(1)
    chapters = read_catalog(home)
    weeks = read_weeks(chapters)
    checks = json.loads((SITE / "self-checks.json").read_text("utf8"))
    unpack_examples(chapters, weeks)
    home_page(home, chapters, weeks, edition)
    for ch in chapters:
        chapter_page(ch, chapters, weeks, edition, checks[str(ch.n)])
    weekly_index(chapters, weeks, edition)
    for week in weeks:
        week_page(week, chapters, weeks, edition)
    topics_page(chapters, edition)
    notes = render_markdown(SITE / "lab-notes.md")
    for link in notes.xpath('.//a[@href="lab-notes.txt"]'):
        link.set("download", "")
    guide_page(notes, "labs/lab-notes.html", notes.find("h1").text_content(), "Lab notes", "notes", edition)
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
            borrowed = html.fragment_fromstring(
                '<section><h2 id="ece-211-materials">ECE 211 materials</h2>'
                '<p>The weekly workflow, independent testing prompts and lab notes adapt teaching practices from '
                '<a href="https://kcchanai.github.io/Basic-Circuit-Analysis/index.html">ECE 211 Circuit Analysis</a>, '
                'prepared for Kapiʻolani Community College with AI-assisted drafting. The programming tasks, cases '
                'and test records were written for ECE 160. The six-level Bloom’s taxonomy illustration and the '
                'loaded-divider illustration are reproduced intact. The Week 3 divider and Week 12 timing comparisons '
                'adapt the circuit examples to programming. The interactive chapter practice follows the '
                '<a href="https://kcchanai.github.io/Basic-Circuit-Analysis/textbook/03-resistive-networks.html#self-check">ECE 211 divider self-check</a> '
                'with new programming cases and feedback. '
                '<a href="https://kcchanai.github.io/Basic-Circuit-Analysis/labs/01-read-one-voltage.html">Bloom’s figure</a> · '
                '<a href="https://kcchanai.github.io/Basic-Circuit-Analysis/labs/03-loaded-divider.html">Divider figure and lab</a> · '
                '<a href="https://kcchanai.github.io/Basic-Circuit-Analysis/labs/report-guide.html">Report and timing examples</a> · '
                '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p></section>')
            root.append(borrowed)
            fonts = html.fragment_fromstring(
                '<section><h2 id="website-typefaces">Website typefaces</h2><p>The website uses DM Sans and DM Serif Text. '
                'Their local font files are distributed under the SIL Open Font License. '
                '<a href="assets/type/dmsans-OFL.txt">DM Sans notice</a> · '
                '<a href="assets/type/dmseriftext-OFL.txt">DM Serif Text notice</a>.</p></section>')
            root.append(fonts)
        guide_page(root, stem + ".html", root.find("h1").text_content(), label, key, edition)
    check_pages()
    print(f"Built {len(chapters)} chapter readers, {len(weeks)} weekly guides and supporting pages for edition {edition}.")


if __name__ == "__main__":
    main()
