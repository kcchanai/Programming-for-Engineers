# Programming for Engineers

An open introductory programming textbook for ECE 160 at Kapiʻolani Community College. [Read the book](https://kcchanai.github.io/Programming-for-Engineers/) or [start Chapter 1](https://kcchanai.github.io/Programming-for-Engineers/chapters/01-source-to-first-run.html).

The eleven chapters include browser JavaScript examples, a required Python Rover compile-and-debug lab, and separate chapter PDFs for offline reading and optional NotebookLM practice. [All example files](docs/labs/ECE160-example-files.zip) · [Learning outcomes](docs/OUTCOME-MAP.md)

## Maintaining the website

GitHub Pages serves `main` from `/docs`. A plain web server can serve the same directory. The published HTML, figures, fonts, example archives, and PDFs travel together. Viewing the book requires no build step.

To rebuild from the public Markdown and example archive already in this repository, use Python 3.10 or later and run these commands from the repository root.

```sh
python -m pip install -r tools/requirements.txt
python tools/build_site.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open [the local preview](http://127.0.0.1:8000/). For a new course edition, first run `python tools/build_site.py --import-from "path/to/Open Textbook"`. This imports the eleven chapter masters and PDFs, the student guide material, figures, licenses, and example files. Review the changes under `docs/`, test the readers and downloads, then push the approved version to `main`.

Original textbook material and figures use [CC BY 4.0](docs/LICENSE.md). Original code uses the [MIT License](docs/LICENSE-CODE.txt). The self-hosted DM Sans and DM Serif Text fonts come with their own notices in [the font directory](docs/assets/type/). [Attributions](docs/ATTRIBUTIONS.md)
