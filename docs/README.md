# ECE 160 · Programming for Engineers

An introductory programming textbook for Kapiʻolani Community College · Fall 2027 · Edition 0.6.1

Welcome to ECE 160. If this is your first college lab, start with one reading and one button. You type a battery reading, press **Show charge**, and see a label such as `Starting charge 60%`. Deciding what that label should tell the next person is already an engineering decision.

You’ll build from that first run to planning deliveries, working with measurements, and designing a tool for someone else. Most examples run as JavaScript in a browser. For the required Campus Rover lab, chapter 6 walks you through building and testing the same route rule in Python. Start with the online chapter or its PDF, a plain-text editor, and somewhere to record a prediction. Optional notebook practice is available alongside the chapters.

## Start here in week 1

1. Open this week’s **module** in Lamakū, the course site. A module groups the reading and activities for the week. The assignment there tells you what to turn in and when it is due.
2. Open [chapter 01 online](chapters/01-source-to-first-run.md) or [download its PDF](Chapter%20PDFs/ECE160-01-source-to-first-run.pdf) and make your first prediction in section 1.1. Make a folder you can find again, such as `ECE160`, and save `battery.html` there as you follow section 1.2. Your first milestone is seeing the report change from `Starting charge 60%` to `Starting charge 42%` in section 1.3.
3. Try the [battery self-check](chapters/01-source-to-first-run.md#15-practice-and-feedback). Predict the display before pressing the button. A prediction that differs from the screen gives you a specific step to investigate. A **lab** is a hands-on investigation. A **checkpoint** asks you to show what you can do individually. The self-check and any notebook practice are ungraded. Lamakū Assignments tells you which work to submit.

You can split the reading across sittings. If you pause, save the file and write one sentence for next time, for example “`battery.html` shows 60%. Next I’ll open section 1.3 and try 42.” If you come back feeling lost, reopen that file and reproduce the last result you recognized. The study times are estimates for planning your week.

## Table of contents

Read a chapter online or download its PDF for offline reading and NotebookLM. Each has section bookmarks, a captioned figure, runnable examples, and a short self-check. When your instructor makes chapter quizzes available, look in the matching notebook’s Studio tab. The PDF self-check is ready to use on its own. The Markdown copy lets you change text size, copy code, or adapt the lesson. In the notebook, use the chapter PDF as the single source.

The study times are planning estimates for reading, the worked runs, and the self-checks. Allow additional time for labs, checkpoints, and the final project.

| Suggested week | Chapter PDF | Study time | What you will do | Markdown |
| --- | --- | --- | --- | --- |
| 1 | [01 · From saved source to a first run](Chapter%20PDFs/ECE160-01-source-to-first-run.pdf) | 50–65 min | Clarify a technician’s request and run the battery readout | [Text 01](chapters/01-source-to-first-run.md) |
| 2 | [02 · Tracing a Campus Rover route](Chapter%20PDFs/ECE160-02-tracing-rover-state.pdf) | 50–65 min | Trace the dispatch rule and explain when the rover must stop | [Text 02](chapters/02-tracing-rover-state.md) |
| 3 | [03 · Turning a formula into a program](Chapter%20PDFs/ECE160-03-formulas-types-and-units.pdf) | 70–90 min | Verify divider tests and check which voltage the meter measures | [Text 03](chapters/03-formulas-types-and-units.md) |
| 4–5 | [04 · Decisions and input checks](Chapter%20PDFs/ECE160-04-decisions-and-input-checks.pdf) | 85–110 min | Review a proposed guard and restore a working version | [Text 04](chapters/04-decisions-and-input-checks.md) |
| 6 | [05 · Loops and the first leg a rover cannot take](Chapter%20PDFs/ECE160-05-loops-and-stop-rules.pdf) | 65–85 min | Compare stopping and skipping with a route that exposes the difference | [Text 05](chapters/05-loops-and-stop-rules.md) |
| 7–8 | [06 · Compile, troubleshoot, and document a Rover program](Chapter%20PDFs/ECE160-06-compile-debug-and-document.pdf) | 90–115 min | Compile Python, repair the build, and repeat independent route tests | [Text 06](chapters/06-compile-debug-and-document.md) |
| 9 | [07 · Functions and known answers](Chapter%20PDFs/ECE160-07-functions-and-known-answers.pdf) | 55–75 min | Give the calculation and the display separate jobs | [Text 07](chapters/07-functions-and-known-answers.md) |
| 10 | [08 · From a data file to a list of measurements](Chapter%20PDFs/ECE160-08-lists-and-data-files.pdf) | 70–90 min | Bound a parser change and preserve the difference between zero and missing | [Text 08](chapters/08-lists-and-data-files.md) |
| 11–12 | [09 · Investigating motion with unevenly spaced measurements](Chapter%20PDFs/ECE160-09-investigating-motion-data.pdf) | 90–115 min | Choose a motion quantity and explain what the samples establish | [Text 09](chapters/09-investigating-motion-data.md) |
| 13–14 | [10 · Designing and building a small engineering tool](Chapter%20PDFs/ECE160-10-designing-an-engineering-tool.pdf) | 55–75 min | Clarify a user decision and build one tested path | [Text 10](chapters/10-designing-an-engineering-tool.md) |
| 15–16 | [11 · Revising a tool and handing it to another person](Chapter%20PDFs/ECE160-11-revision-and-handoff.pdf) | 75–95 min | Review the changed lines and justify accepting or restoring a version | [Text 11](chapters/11-revision-and-handoff.md) |

Think of the equipment-desk examples as a fictional campus shift. You can invent the classroom stops, choose a reading worth checking, or design a tool for someone in your own club, class, or workplace. The examples use synthetic data and can all be completed individually.

## Find a concept again

- [Inputs, outputs, and algorithms in the battery example](chapters/01-source-to-first-run.md#11-give-a-technician-a-useful-readout)
- [Variables, assignment, and tracing the rover’s charge](chapters/02-tracing-rover-state.md#22-a-hand-trace-keeps-two-numbers-separate)
- [Loops and when to stop](chapters/05-loops-and-stop-rules.md#52-from-a-trace-to-the-repeated-steps)
- [How to read a Python compiler error](chapters/06-compile-debug-and-document.md#63-cause-and-repair-a-compiler-error)
- [What goes into a function and what it returns](chapters/07-functions-and-known-answers.md#72-specify-the-contract-before-implementing-it)
- [How to read a CSV row and identify its fields](chapters/08-lists-and-data-files.md#81-keep-time-and-position-together)

- [Clarifying a request and writing an observable acceptance test](chapters/01-source-to-first-run.md#11-give-a-technician-a-useful-readout)
- [A repeatable set of tests for the compiled Rover](chapters/06-compile-debug-and-document.md#64-a-successful-build-can-still-give-a-wrong-answer)
- [Choosing a motion quantity and checking the model](chapters/09-investigating-motion-data.md#94-test-a-scientific-claim-and-debug-the-tool)
- [Comparing a proposed change, running tests, and restoring the working copy](chapters/11-revision-and-handoff.md#113-run-and-inspect-the-revision)

## Study a chapter

Begin with the person in the example. What are they giving the program, and what question should its output answer? Write one prediction before scrolling to the expected output. Run the example. If something differs, follow a single value from the input to the first place where your paper result and the program part company.

A full page of code can be a lot to take in. Follow the named lines just above the example on your first pass. Save the **whole** program so the browser or Python has everything it needs. Change one input and see whether your prediction matches. In each chapter, section 5 after the chapter number (for example, 2.5) gives you a self-check. The next section connects it to the lab or project.

**Asking for help is part of lab work.** You can ask when you’re stuck opening a file as well as when a calculation surprises you. In Lamakū, look for your instructor’s worked example each instructional Monday. Use the optional Course Questions topic or send private UH email. For example, you might write, “I’m in 1.3. I entered 42 and pressed Show charge. It still says 60%. What should I check first?” If you’re unsure how to start, name the instruction or word you want someone to walk through. Submit assigned work through Lamakū Assignments, where your instructor can respond to your reasoning.

Start a lab by asking who will use the output and what they will decide. Work out one answer before a person or coding assistant drafts a change. Save your working copy and try the proposed change on fictional inputs in a second copy. By the capstone, you choose the tests, explain which version to keep, and name a claim your measurements cannot settle. Each chapter supplies a runnable example and a proposal you can investigate on your own.

## Run an example

The [example files for all chapters](labs/ECE160-example-files.zip) give you the programs already typed. A ZIP file bundles files together. Save it to a folder you can find and choose the extract or unzip option on your device, then open the chapter’s files from that folder. Each PDF also carries a ZIP in its attachments panel. If your PDF viewer hides attachments, use the complete example printed in the chapter or the download linked here.

To make a browser program yourself, copy the whole HTML example from its first line through `</html>`. Save it in a plain-text file using the suggested `.html` name and UTF-8 encoding, and open the saved file in a browser. The JavaScript is already inside. After an edit, save in the editor and reload the file in the browser. The tiny datasets and examples run locally.

Each PDF contains its figure, caption, and the values you need for the problem. Use the chapter bookmarks to jump between the worked example, self-check, and independent task. In Markdown, selecting the figure opens a scalable drawing. Keep the `figures/` folder beside `chapters/` for offline Markdown reading.

On a small screen, use a reader with word wrap, or turn on word wrap in a plain-text editor. A long source line can then occupy two display lines and still copy as one. For the wide Rover trace tables, the paragraph immediately below the table walks through the same route in reading order.

For the required week 7 lab, save the supplied Python source and open a terminal in its folder. With Python 3 (CPython), run `python -m compileall -b -f rover.py` to write `rover.pyc`. After the build succeeds, run that compiled file on your predicted route. The chapter walks through a failed compile, a separate route error, and the week 8 individual checkpoint. See the [Rover starter](labs/rover.py) and [chapter 06 instructions](chapters/06-compile-debug-and-document.md).

## Study and lab materials

- [Notebook setup and study guide](NOTEBOOK-STUDY-GUIDE.md) gives a one-question-at-a-time practice method and an equivalent paper-and-editor route. Generated practice is ungraded.
- [Campus Rover browser practice](labs/campus-rover.html) and [blank verification memo](labs/campus-rover-memo.html) are original, local companions to chapters 02, 04, and 05. Download the two HTML files together, then open the lab in a browser. The completed memo can be saved as HTML. Plain text with the same evidence also works.
- [Learning-outcome map](OUTCOME-MAP.md) identifies the evidence for each required course outcome.
- [License scope](LICENSE.md), [software license](LICENSE-CODE.txt), and [attributions](ATTRIBUTIONS.md) travel with redistributions.

## Using course tools

A browser, a text editor, Python 3 (CPython), and these files support the no-AI route. Gemini Canvas is optional for app drafts or hints when an assignment allows it. Save runnable source outside the chat. The Python lab requires your own build, diagnostic, and test results. A restricted Google Site may be offered for a portfolio excerpt. Submit official work and receive feedback privately in Lamakū. Use synthetic data with AI, keep private course information in approved systems, and follow each assignment's individual-work directions.

The Campus Rover uses a **minimum battery reserve**. Chapter 04 compares that rule with a **maximum payload** to show how the direction of a comparison follows from the engineering requirement.
