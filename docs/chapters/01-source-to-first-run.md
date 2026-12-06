# 01 · From saved source to a first run

ECE 160 · Edition 0.6.1 · Suggested week 1 · 50–65 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (1.5)](#15-practice-and-feedback) · [Try it on your own (1.6)](#16-baseline-lab-and-independent-demonstration)

**Before you start.** If this is your first college programming class, begin with the battery reading in 1.1. You can make the first prediction on paper. In 1.2 you’ll use a plain-text editor to save a file and a browser to open it. The weekly Lamakū assignment tells you what to turn in. The worked example and self-check here are for practice.

**By the end.** You’ll be able to press a button, trace a reading from the box to the screen, and change the message yourself. Those steps begin course outcome O1, writing a plan a computer can follow.

## 1.1 Give a technician a useful readout

At a campus equipment desk, you pick up a power bank with a note that says “60.” Is that its charge, or the number of minutes left to charge it? The next person needs a label. On paper, write what you’d want them to see if the gauge reads 60 percent. Our program will display `Starting charge 60%` when someone presses a button.

The **input** is what you give the program, here the characters you type in the box. The **output** is what it produces, here the note below the button. Try being the program for a moment. Read the entry, remember it, and write it between the words “Starting charge” and a percent sign. Those repeatable steps are an **algorithm**.

**Source code** is the text you save to tell the computer those steps. This file uses two languages. HTML puts a box, a button, and a paragraph on the page. JavaScript tells the browser what to do when someone presses the button. The browser can run both parts of this example from a saved file.

Pick another gauge reading and write one line you think the button will display. If you’re unsure what to write, circle the part you want to check, such as whether the percent sign will appear. Keep that first prediction. You’ll try it when the page opens.

**Turn a request into a test.** The technician asks for another feature. “Warn me when a power bank is low so I know which ones to charge before class.” You might wonder what *low* means. That’s a question for the person using the tool. Ask, “If the gauge reads exactly 20%, do you charge it?” The technician answers, “Yes. Charge anything at or below 20%.”

Write what another person could actually see. *When the technician enters 20 and presses Show charge, display Recharge. With 21, display Ready.* This pair is an **acceptance test**, a prediction based on the user’s decision that you can check against a finished tool. The starter below teaches just the first step, displaying the reading. Keep the two predictions for a future version with a warning.

## 1.2 Save and open a program

1. Open a plain-text editor, such as Notepad on Windows or TextEdit in plain-text mode on macOS. This is where you’ll edit the instructions. If you have the chapter example files, open `battery.html` in the editor. To make the file yourself, copy from `<!doctype html>` through `</html>`, including those two lines. Leave out any lines of three tildes around the example.
2. Save a copy in a folder you can find again, such as `ECE160`. Name it `battery.html`. The ending `.html` tells the browser what kind of file to open. Use UTF-8 if the editor asks how to save the text. If the name ends in `.html.txt`, use **Save As**, choose **All files** if offered, and enter `battery.html`.
3. Leave the editor open. Open the same file in a browser by dragging it from its folder into a browser window or using **Open File**. Look for a box showing 60, a **Show charge** button, and a waiting message. Click the button, or press Tab until it has focus and then press Enter or Space.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Starting battery charge</title>
<main>
<h1>Starting battery charge</h1>
<label for="reading">Gauge reading in percent</label>
<input id="reading" value="60">
<button id="show" type="button">Show charge</button>
<p id="report" role="status">Waiting for a reading.</p>
</main>
<script>
const field = document.getElementById("reading");
const report = document.getElementById("report");

document.getElementById("show").addEventListener("click", function () {
  const reading = field.value;
  report.textContent = "Starting charge " + reading + "%";
});
</script>
</html>
~~~

If the browser shows lines beginning with `<` instead of the button, check the file ending in step 2. Once the button appears, you have the page running. Focus first on what happens when you press it. You’ll trace the two lines that make the report below.

On a fresh page the report reads `Waiting for a reading.` Leave 60 in the box and activate **Show charge**. The result should read:

~~~text
Starting charge 60%
~~~

Find `<input id="reading" value="60">` in the editor and the box showing 60 in the browser. Those are two views of the same control. The `id` is a name the page uses to find it. Inside `<script>`, `getElementById("reading")` finds that box and `field` is our name for it. In the same way, `report` refers to the paragraph where the answer will appear.

Now look inside the braces `{` and `}` following `"click"`. A click is an **event**. The code listening for it, the **event listener**, runs the two instructions inside those braces each time the button is activated. Trace the first instruction to the box and the second to the report.

| Instruction inside the action | What happens when the field holds `60` |
| --- | --- |
| `const reading = field.value;` | Read the box and give its current text, `"60"`, the name `reading` for this call. |
| `report.textContent = "Starting charge " + reading + "%";` | Join three pieces of text and replace the report with `Starting charge 60%`. |

In programming, an **assignment** stores a value. In the line beginning `report.textContent =`, the browser works out the text on the right, then puts that result in the paragraph named on the left. In Lamakū, an *assignment* is coursework you turn in.

A **string** is text, even when all its characters look like digits. In `const reading = field.value;` the browser reads the text on the right and gives it the name on the left. In the next line, `+` joins the three pieces of text. In the source, quotation marks show where a string begins and ends. Try your own predicted reading now and compare it with the report.

## 1.3 One edit to the input, one edit to the source

Enter 42 without activating the button. Predict what the paragraph will show now and what it will show after you activate the button. Try it. The report still shows the reading from the last button press. After activation the expected line is:

~~~text
Starting charge 42%
~~~

[![Three frames show the entry and the report. With 42 typed, the report still shows 60%. Activating Show charge changes the report to 42%.](../figures/01-battery-button-event.png)](../figures/01-battery-button-event.svg)

**Figure 1.1. Typing a value and activating Show charge.** After reporting 60%, type 42 and watch the entry and report separately. Which one changes immediately? Try a third value and predict what the report will say before and after you activate **Show charge**.

Now change the word `Starting` in the JavaScript string to `Measured` in the editor. Save. Reload the browser tab, enter 42 again, and activate the button. You should get `Measured charge 42%`. Editing an input changes data for a run. Editing the saved string changes the instruction used on subsequent runs.

An **expected output** is what you predict. The **actual output** is what the program shows. Record both, even when they differ. For example, “I typed 42. I expected `Measured charge 42%`. I saw ___.” If you still see `Starting`, that one word gives you somewhere to look. Check which file you saved and which one the browser opened. If you stop here, keep your working file and this note. Next time, start at 1.4.

## 1.4 A readout that never changes

Start with a copy of the original working program from section 1.2. Move `const reading = field.value;` to the blank line above the event listener. Delete its original occurrence so the program reads the field only once. Imagine a technician who starts with 60, types 42, then presses the button. Predict the reported reading before running the changed copy.

The altered program still reports the value captured when the page opened, usually 60. The button can run successfully and still report stale information. To fix it, read `field.value` inside the action that needs the latest value. Verify by making two different entries in one visit to the page.

If a change to a message seems to vanish, save the file and reload the browser tab that points to that exact file. Look at its name if you have both the original and a practice copy open.

## 1.5 Practice and feedback

**Self-check.** Type `07` in the original battery page. Predict what the volunteer will see when you press **Show charge**, then try it. Explain what happens to the leading zero.

**Check your result.** The report reads `Starting charge 07%`. Section 1.2 joins the characters you typed to the label. A displayed percentage shows what the user entered. To decide whether a reading is physically possible, the program would also need an acceptable range.

## 1.6 Baseline lab and independent demonstration

A **baseline** is a starting point. This lab helps you and your instructor see which steps make sense and where a demonstration would help. Open the week 1 assignment in Lamakū for the due date and submission directions.

Imagine someone borrowing a cable for a campus event. Before opening the editor, decide what they should see for a length of 2.5. Ask one question about the unit or wording. If you’re studying on your own, play the borrower and write down the answer you chose. Sketch the label, including the unit.

Save a copy of the battery page as `length.html`. Change the visible label to `Cable length in metres`, the button to `Show length`, and the page title and heading to suit the borrower. Keep the `id` names so the program can still find the controls. Write the line that sets `report.textContent` yourself, using `reading`. Run your 2.5 case and a second entry. Keep the file and both results. Explain which line read the box and which wrote the label. If a tool suggested an edit, describe what you observed when you tried it.

## 1.7 Recap and notebook practice

You can now follow one reading all the way through the program. The input box holds text, the button’s event starts the action, `reading` holds the text for this click, and the paragraph shows the output. To investigate an old value, ask when the program last read the box.

Practise on paper or in your editor with 1.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Use 1.2 to ask which action reads the gauge. Let me name it before revealing the answer.
- **Trace with a tutor.** Use 1.3 to change a reading twice. Ask for the next displayed line and wait.
- **Debug.** Using 1.1 and 1.4, let me ask the technician one question and predict an observable test before you suggest a change.

[Weekly contents](../README.md#table-of-contents) · [Next · 02 Tracing a Rover route](02-tracing-rover-state.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
