# Programming for Engineers

An open introductory programming textbook for ECE 160 at Kapiʻolani Community College. [Read the book](https://kcchanai.github.io/Programming-for-Engineers/) or [start Chapter 1](https://kcchanai.github.io/Programming-for-Engineers/chapters/01-source-to-first-run.html).

The eleven chapters include browser JavaScript examples, a required Python Rover compile-and-debug lab, and separate chapter PDFs for offline reading and optional NotebookLM practice. [All example files](docs/labs/ECE160-example-files.zip) · [Learning outcomes](docs/OUTCOME-MAP.md)

## Finding your work

- [Weekly labs and projects](https://kcchanai.github.io/Programming-for-Engineers/labs/index.html) connect each of the 16 weeks to the reading, starter files, a test and evidence to keep.
- [Lab notes](https://kcchanai.github.io/Programming-for-Engineers/labs/lab-notes.html) show how to record a surprising result and a Python repair. [Blank notes template](docs/labs/lab-notes.txt)
- [Topic index](https://kcchanai.github.io/Programming-for-Engineers/topics.html) links directly to explanations in the chapters.
- Choose **Try a self-check** in any chapter. Predict the result, check it, and try a different input. The hint and worked solution for the first case also open with JavaScript disabled. Practice is ungraded.

For offline reading, download this repository as a ZIP, extract it and open `docs/index.html` in a browser. Keep the folders together so the examples and figures open from the book. Use Lamakū for current assignments and submissions.

## Maintaining the website

GitHub Pages serves `main` from `/docs`. A plain web server can serve the same directory. The published HTML, figures, fonts, example archives, and PDFs travel together. Viewing the book requires no build step.

To rebuild from the public Markdown and example archive already in this repository, use Python 3.10 or later and run these commands from the repository root.

```sh
python -m pip install -r tools/requirements.txt
python tools/build_site.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open [the local preview](http://127.0.0.1:8000/). For a new course edition, first run `python tools/build_site.py --import-from "path/to/Open Textbook"`. This imports the eleven chapter masters and PDFs, the student guide material, figures, licenses, and example files. Review the changes under `docs/`, test the readers and downloads, then push the approved version to `main`.

Edit the weekly activities in [weeks.json](site/weeks.json), concept links in [topics.json](site/topics.json) and lab advice in [lab-notes.md](site/lab-notes.md). The builder checks the week-to-chapter mapping, local files, section links and figure descriptions. Run it again after editing these sources and include the generated pages in the same commit.

The chapter's section 5 supplies the first self-check and its original explanation. [Self-check cases](site/self-checks.json) supply the interactive fields, hints, worked steps, and variations. Check each prediction against its runnable example when editing a case.

Original textbook material and figures use [CC BY 4.0](docs/LICENSE.md). Original code uses the [MIT License](docs/LICENSE-CODE.txt). The six-level learning diagram and loaded-divider figure come from ECE 211 under CC BY 4.0. [Website attributions and adaptations](https://kcchanai.github.io/Programming-for-Engineers/ATTRIBUTIONS.html#ece-211-materials) · [Textbook sources](docs/ATTRIBUTIONS.md) · [Font notices](docs/assets/type/)
