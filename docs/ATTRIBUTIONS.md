# Attributions and source notes

ECE 160 · Programming for Engineers · Edition 0.6.1

The chapters, worked programs, self-checks, synthetic measurements, hand calculations, bundled browser companions, and Python Rover starter and test runner were prepared for this edition. Attribute original material by title and edition. The [license file](LICENSE.md) describes how to credit adaptations. No named personal attribution is requested.

| Source | Use in this book |
| --- | --- |
| *ECE 160 Programming for Engineers*, revised Fall 2027 syllabus, opening student learning outcomes and draft calendar | The [outcome map](OUTCOME-MAP.md) reproduces the four course outcomes. The calendar informs the suggested week groupings. Grading, exams, and presentation arrangements belong to the course assignment materials. |
| *ECE 160 Redesigned Syllabus Ideas* and the Fall 2027 app-engineering redesign notes | Informed independent predictions, tested revisions, units work, the motion explorer, and the capstone handoff. The revised syllabus and approved textbook plan establish the primary-reading role and real compiler lab. |
| *ECE160-Pilot01-Campus-Rover-Lab.html*, *ECE160-Pilot01-Campus-Rover-Memo-Template.html*, and pilot instructor readout, November 2026 | Supplied the minimum-reserve rule, ordered stop, comparison of strict and inclusive decisions, and expected/actual memo structure. The [practice lab](labs/campus-rover.html) and [blank memo](labs/campus-rover-memo.html) are new implementations. The original pilot and instructor answer file are not part of the distributed book. |
| HTML-first authoring, optional field-guide, and performance-assessment briefs | Informed portable memos, an accessible quick-start, chapter-citation practice, and private individual explanations. |

The current Fall 2027 syllabus specifies a minimum charge reserve for Campus Rover. It uses browser JavaScript for the main sequence and requires a Python 3 (CPython) compile-and-debug lab. An earlier Markdown export described a load limit and left the tools open. The current syllabus and the instructor’s selections govern those details here.

The battery simulation uses costs measured in percentage points. The maximum-payload example is a separate transfer exercise. The divider, motion, and force examples use stated idealized models and synthetic figures created for this edition.

## Chapter illustrations

The eleven figures were first issued with edition 0.1 and are available as a PNG and a scalable SVG. Edition 0.4 revised Figure 6.1 to follow the Python source through bytecode compilation and the reserve test. Credit a reused figure by figure number and title, chapter, book title, and edition. The [educational content license](LICENSE.md) covers the figures.

Figures 2.1 and 5.1 share a rover illustration made with the built-in OpenAI image-generation tool. The route diagrams, battery calculations, and labels were composed separately. The following prompt describes the artwork.

> Create an original side-view illustration of a small campus delivery rover parked and facing right. Compact teal body, light cream cargo lid, two visible rubber wheels, clean dark ink contours. Use a simple engineering field-guide style legible at thumbnail size. Isolate the complete vehicle on a transparent background. Omit lettering, logos, scenery and shadows.

## Engineering and language references

- The divider uses an ideal, unloaded series circuit and Ohm’s law. [OpenStax, series resistors](https://openstax.org/books/university-physics-volume-2/pages/10-2-resistors-in-series-and-parallel)
- The motion and cart examples use one-dimensional displacement, interval average velocity, average speed over a trip, and the force component along the track. [OpenStax, displacement and average velocity](https://openstax.org/books/university-physics-volume-1/pages/3-1-position-displacement-and-average-velocity) · [OpenStax, speed](https://openstax.org/books/university-physics-volume-1/pages/3-2-instantaneous-velocity-and-speed) · [OpenStax, Newton’s second law](https://openstax.org/books/university-physics-volume-1/pages/5-3-newtons-second-law)
- JavaScript’s number representation and safe-integer range inform the capstone’s exact comparison of whole hundredths of a newton. [ECMAScript Number type](https://tc39.es/ecma262/multipage/ecmascript-data-types-and-values.html#sec-ecmascript-language-types-number-type) · [Safe integers](https://tc39.es/ecma262/multipage/numbers-and-dates.html#sec-number.issafeinteger)

## Tool and license references

- Google's documentation describes supported source types, chapter selection, and how to find cited passages. [Import sources](https://support.google.com/gemininotebook/answer/16215270?hl=en) · [Use source-based chat](https://support.google.com/gemininotebook/answer/16179559?hl=en)
- Google's study-aid documentation describes flashcards, quizzes, and available difficulty controls. [Generate flashcards or quizzes](https://support.google.com/gemininotebook/answer/16958963?hl=en)
- UH documents student account eligibility and guidance for handling data. [Notebook at UH](https://www.hawaii.edu/google/notebook/index.html)
- The Python documentation explains CPython bytecode and the build options used to write a fresh `.pyc` beside its source. [Python glossary on bytecode](https://docs.python.org/3/glossary.html#term-bytecode) · [compileall options](https://docs.python.org/3/library/compileall.html#command-line-use)
- Creative Commons provides the open text license. The Open Source Initiative provides the standard software license. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [MIT License](https://opensource.org/license/mit)
