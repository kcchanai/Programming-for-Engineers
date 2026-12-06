# Lab notes someone can check

Imagine opening your project a week from now. Which file worked? What did you think would happen? A short note with the input and the result can get you back to that point. These are ways to organize your thinking. Check the current Lamakū assignment for what to submit and use Lamakū Assignments for private submissions.

[Download a blank text template](lab-notes.txt) · [Open the Rover memo](campus-rover-memo.html) · [Find your week](index.html)

## Start with one run

1. **Name a decision.** Who will use the answer? What could go wrong if the program were off by one step or one unit?
2. **Predict before running.** Write the input, unit and answer you expect. A sketch or a row of hand arithmetic is enough. If you are unsure, underline the step you want to check.
3. **Try it.** Record the filename, what you pressed or typed, and the actual output. Label any value taken from the book as a reference. Only describe a run you performed as your own observation.
4. **Investigate a difference.** Find the first value where the program and your paper trace disagree. Change one thing in a copy. Run the same input again, then repeat a case that already worked.
5. **Explain your decision.** Try “I kept ___ because I observed ___.” Include one question the run leaves open. If the first result matched, try a nearby case that might expose a wrong rule.

## Two examples of evidence

### A report that still says 60%

A sample lab note might read, “I opened `battery.html`, pressed **Show charge** and saw 60%. I entered 42 and expected the note to change while I typed. It stayed at 60% until I pressed the button. I tried 37 and saw the same pattern. The browser reads the box when the button is pressed.”

The first guess was useful. It led to a second test of *when* the browser reads the box. You can check both runs in the [battery example](../examples/01/battery.html).

### A build that succeeds with the wrong rule

This is a worked example for practice. Use your own run and actual diagnostic for the Python lab. Start with 50% charge and a 20% reserve. The next leg costs 30 points. The dispatcher allows a landing exactly at reserve, so the hand prediction is one completed leg and 20% left.

| Version of the stop test | Observed example result | Decision |
| --- | --- | --- |
| `projected <= reserve` | 0 legs, 50% | Reject this change. It stops at equality. |
| `projected < reserve` | 1 leg, 20% | Keep it for the boundary case. |
| Restored rule with `40 20 3 5 30 1` | 1 leg, 35% | The earlier blocked route still stops in the right place. |

A successful compile establishes that Python could build the file. The route test checks what it does. Record your Python version, command, the actual error from the deliberate missing colon, the repair and the successful rebuild. Use the freshly compiled file for your tests. [Chapter 6 build and diagnostic](../chapters/06-compile-debug-and-document.html#62-build-a-known-working-version)

## Teach yourself an unfamiliar program

Bloom’s revised taxonomy names six kinds of thinking. You can move between them. If designing a test feels difficult, return to a familiar input and follow one value. The weekly prompts emphasize **analyzing** how the parts work together, **evaluating** a claim against evidence and **creating** a test or solution of your own.

[![A six-level pyramid rises from Remember, Understand and Apply to Analyze, Evaluate and Create. A bracket highlights the last three. The list below gives a programming example at every level.](../assets/blooms-taxonomy.png)](../assets/blooms-taxonomy.png)

**Figure 1. Six ways to approach a programming problem.** Select the illustration to enlarge it. The examples below follow the pyramid from its base to its tip. [Figure credit](../ATTRIBUTIONS.html#ece-211-materials)

### Six levels in the Rover lab

- **Remember.** Recall the meaning of the reserve.
- **Understand.** Describe what “at least 20%” means for the driver.
- **Apply.** Subtract a leg cost from the charge on the gauge.
- **Analyze.** Find the first row where the two dispatch rules make different decisions.
- **Evaluate.** Use the dispatcher’s wording and a measured run to justify keeping one rule.
- **Create.** Invent a new route where a tempting shortcut would send the rover to a stop it cannot reach.

Close the worked example and predict what would happen with a different input. The part you can explain in your own words is a good starting point for your next lab. [David Krathwohl’s 2002 overview of the revised taxonomy (ERIC summary)](https://eric.ed.gov/?id=EJ667155)

## Work on paper, in an editor or with an assistant

You can sketch a route by hand, type a short note or use the blank template. For a chart, label both axes and give the units. Add a sentence naming a value someone can check against the source data. With a screenshot, include the input and result as text so a reader can follow the test without the image.

If an assignment permits AI help, keep a working version and give the assistant one small job. Use synthetic data. Keep personal information, instructor feedback and coursework containing private details in approved course systems.

> I’m testing a minimum reserve. Ask me for a prediction, then wait. Give one hint if I need it. Show which comparison you would change and why. Leave the rest of my program alone. Let me choose the test and decide whether to keep the edit.

Compare the changed lines with your copy. Check a cited passage or run your own case. Label advice as a suggestion until you verify it. Note what the tool proposed, what you observed and what you decided. On paper you can do the same review by comparing the two versions in a chapter. [Optional notebook practice](../NOTEBOOK-STUDY-GUIDE.html)

## When you get stuck

If a program fails before you reach the first example, you can still ask for help. Give the step, what you expected and the first message you saw. For instance, “I’m in 6.2. I typed `ls` and saw my folder, but I can’t find `rover.py`. How do I open the right folder?” Use Lamakū Course Questions for general questions or private UH email for individual concerns. Omit usernames and private folder names.

Before stopping, write the filename, the last result you trust and the next test you want to try. That gives you a way back into the work.
