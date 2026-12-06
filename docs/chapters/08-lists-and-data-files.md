# 08 · From a data file to a list of measurements

ECE 160 · Edition 0.6.1 · Suggested week 10 · 70–90 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (8.5)](#85-practice-and-feedback) · [Try it on your own (8.6)](#86-file-reading-investigation-and-independent-demonstration)

**Before you start.** A sensor reading can be a real zero. An empty space means you still need a reading. You’ll use a browser and two kinds of saved files. The `.csv` file holds the measurements. The `.html` file holds the program that reads them. Start with the three lines of data in 8.1.

**By the end.** You’ll be able to open a local data file, follow one reading into a list, and tell a lab partner the file line to check when a reading has a problem. This develops O1 (design an algorithm) and O3 (investigate by writing, testing, and debugging).

## 8.1 Keep time and position together

A classmate sends you a file from a cart sensor. One row says `1,2`. Which number is the time? Look at the first line, the **header**. In `t_s,x_m`, the first label means time in seconds and the second means position in metres. A **CSV** file is text with **comma-separated values**. A comma divides one entry, or **field**, from the next. Your job is to tell the team which readings can go on the graph, including a genuine measurement of 0 m.

Save this first sample as `cart.csv` in a plain-text editor:

~~~csv
t_s,x_m
0,0
1,2
~~~

Read the file as a little table. The row `0,0` says “at 0 s, the cart was at 0 m.” The row `1,2` says “at 1 s, it was at 2 m.” The comma stays in the file. It tells the reader where one field ends and the next begins. The time and position in a row belong together.

Think of copying each observation onto one card with two labels, `time` and `position`. In JavaScript an **object** keeps named values together like that card. An **array** holds the cards in order. Its **index** tells you which card to pick up. The first card is at index 0, the second at 1. Say `rows[1].position` aloud as “pick the second observation, then read its position.” In our sample that gives 2 m. The header labels the cards and takes up a line in the file.

## 8.2 Three layers of a file reader

When you choose a file, the browser reads its text. A **parser** splits that text into pieces with meaning. **Validation** checks each piece before accepting a row. Our file has two unquoted fields per row, with decimal numbers such as `1`, `-2`, or `0.2`. You may also see `2e-1`, another way to write 0.2. The example already checks the way each number is written. On a first reading, follow one ordinary row through those checks.

Trace just one line, `1, 2`. The space after the comma is allowed.

| Step | What the program has |
| --- | --- |
| Read the line. | The one string `"1, 2"` |
| Split it at the comma. | Two strings, `"1"` and `" 2"` |
| Trim spaces at the ends and check both fields. | `"1"` and `"2"`, both present |
| Convert the valid fields and save the observation. | One object, `{time: 1, position: 2}`, containing numbers |

Now cover the 2 on the original line. Splitting `1,` still produces two strings, but the second is empty. Reporting the file line lets your partner find the missing entry before it can affect a graph.

## 8.3 Load a real local file

1. Save the whole block below as `reader.html` in the folder where you saved `cart.csv` in section 8.1. Open `reader.html` in your browser.
2. Before pressing **Try sample**, predict the number of measurements and the first and last positions. Press it and compare. This button uses the two rows already built into the page.
3. Stay on the reader page. Use **Local motion CSV file** to choose `cart.csv`. Look for the same three results. If **Try sample** worked but choosing the file gives a different result, you’ve narrowed the search to the file or your selection. Open `cart.csv` in the text editor and compare its three lines with 8.1, starting with the header.

For your first reading of the code, follow one measurement through `readSamples`. Find `const rows = []`, where the list starts empty, and `rows.push(...)`, where the program adds a checked observation. Both the sample button and the file picker send their text through this same reader.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Motion file reader</title>
<main>
<h1>Motion file reader</h1>
<label for="file">Local motion CSV file</label>
<input type="file" id="file" accept=".csv,text/csv">
<button id="sample" type="button">Try sample</button>
<pre id="report" role="status">Choose a file or try the sample.</pre>
</main>
<script>
const report = document.getElementById("report");
const picker = document.getElementById("file");
function readSamples(text) {
  const lines = text.trimEnd().split(/\r?\n/);
  if (lines[0].trim() !== "t_s,x_m") throw Error("Expected header t_s,x_m.");
  if (lines.length === 1) throw Error("No measurements.");
  const rows = [];
  const decimal = /^[+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?$/i;
  for (let i = 1; i < lines.length; i += 1) {
    const fields = lines[i].split(",").map(field => field.trim());
    const label = "Line " + (i + 1);
    if (fields.length !== 2) throw Error(label + ": expected two fields.");
    if (fields.includes("")) throw Error(label + ": missing value.");
    const time = Number(fields[0]);
    const position = Number(fields[1]);
    if (!Number.isFinite(time) || !Number.isFinite(position)) {
      throw Error(label + ": use finite numbers.");
    }
    if (!fields.every(field => decimal.test(field))) {
      throw Error(label + ": use decimal notation.");
    }
    rows.push({time: time, position: position});
  }
  return rows;
}
function show(text) {
  try {
    const rows = readSamples(text);
    report.textContent = "Samples " + rows.length +
      "\nFirst position " + rows[0].position + " m" +
      "\nLast position " + rows[rows.length - 1].position + " m";
  } catch (problem) {
    report.textContent = problem.message;
  }
}
document.getElementById("sample").onclick = function () {
  picker.value = "";
  show("t_s,x_m\n0,0\n1,2");
};
picker.onchange = async function () {
  const file = picker.files[0];
  if (!file) {
    report.textContent = "Choose a file or try the sample.";
    return;
  }
  report.textContent = "Reading selected file…";
  try {
    const text = await file.text();
    if (picker.files[0] === file) show(text);
  } catch (problem) {
    if (picker.files[0] === file) report.textContent = "The file could not be read.";
  }
};
</script>
</html>
~~~

Expected output for either way of supplying the first sample:

~~~text
Samples 2
First position 0 m
Last position 2 m
~~~

Read the three parts of `for (let i = 1; i < lines.length; i += 1)` as “start at 1, keep going while there is a line at this index, move on by 1 after each pass.” `lines[0]` holds the header. When `i` is 1, `lines[1]` is file line 2 and the new observation goes into `rows[0]`. Use the file line number when writing to the person who will fix the file. Use the array index when asking JavaScript for a saved observation.

When a field fails a check, `throw Error(...)` stops reading that input. The `catch` in `show` puts the message on screen. The file-picker code at the bottom handles timing. `await file.text()` waits for the chosen file while the page can still respond. If you choose something else in the meantime, only your latest choice can update the screen. **Try sample** clears the file selection.

## 8.4 Predict where a faulty file will fail

Save the following as a second file, `missing.csv`. The trailing comma on the last line is intentional. Predict what an unguarded numeric conversion might store and which line this reader reports. Select that file.

~~~csv
t_s,x_m
0,0
1,
~~~

Expected output:

~~~text
Line 3: missing value.
~~~

[![The CSV header supplies names. File lines 2 and 3 map to array entries zero and one. In the damaged file, line 3 has an empty position. Validation stops before appending it.](../figures/08-csv-lines-and-array-indices.png)](../figures/08-csv-lines-and-array-indices.svg)

**Figure 8.1. How file lines become array entries.** In the valid file, line 2 contains `0,0` and becomes `rows[0]`. Line 3 contains `1,2` and becomes `rows[1]`. Trace the same line after deleting its last value. Which line number should the error report, and why would storing a zero be misleading?

To see how a missing measurement can look like a real zero, work in a copy of `reader.html`.

1. Change `field => field.trim()` to `field => field.trim() || "0"`. Read the first version as “take each field and trim its spaces.” The changed version supplies the text `"0"` when trimming leaves the field empty.
2. Predict the last position for `missing.csv`. Save and reload the changed page, select the damaged file, and look at **Last position**. Can you point to a measured zero in that last field, or did the changed instruction put it there?
3. Restore the original code and confirm that `missing.csv` again reports line 3. In this exercise you have the original `cart.csv` to consult. It records 2 m on that row. Use that evidence to repair a copy of the damaged file, save it, and select it again. If the picker keeps the previous selection, activate **Try sample** first. For a real missing measurement with no original record, leave the gap visible and ask the person who collected it.

**Decide which part gets to interpret the data.** Trace a measurement through the tool. The file picker reads the text. The parser separates the fields. Its checks decide whether they are usable. A calculation can then use the numeric rows, and the display can label the result. A small change at one step can alter everything that follows.

Give a partner or an optional coding assistant one small task. “Review just `readSamples`. Try one file with the header `t_s,x_m` and the row `1,0`. Try a second file with the same header and the row `1,`. Show me the first place they differ. Ask before filling any gap.” On your own, use the printed edit above as the proposed change. Predict, then run the two files. The working reader accepts one row for the measured zero and reports a missing value on **line 2** of the other file. These files each have one data row. The earlier `missing.csv` had two, so its error was on line 3.

## 8.5 Practice and feedback

**Self-check.** Edit the second measurement in a copy of the sample CSV to `1,2,7`. Predict the line number the reader will flag. Save the file and open it with the file picker from section 8.3.

**Check your result.** The reader reports `Line 3: expected two fields.` The header occupies line 1, and the first measurement occupies line 2. On line 3, check the number of comma-separated fields before interpreting any one number as time or position.

## 8.6 File-reading investigation and independent demonstration

Can a missing position slip into a dataset as a plausible zero? Write your own row-processing loop or repair the copy that fills blanks with `"0"`. Use a valid zero, a missing value, and an invalid value of your choice. Predict the results before selection, keep the reported line numbers, and rerun the valid file after the fix.

Explain why a later graph could look entirely reasonable with the wrong data. If AI suggests silently skipping bad rows, compare the number of readings and actual messages for your same three files. Document the choice you made and why.

## 8.7 Recap and notebook practice

A CSV record becomes useful after parsing and validation. Array indices begin at zero. A file line number tells the person correcting the data exactly where to look. Preserve the association between a time and its position.

Practise on paper or in your editor with 8.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Use 8.1 to ask me what belongs in one observation object.
- **Trace with a tutor.** From 8.3, ask me to map one array index to its source line and wait for my reasoning.
- **Debug.** Using 8.4, ask what change I would allow in the parser and which two file rows would reveal an invented zero.

[Previous · 07 Functions and known answers](07-functions-and-known-answers.md) · [Weekly contents](../README.md#table-of-contents) · [Next · 09 Investigating motion data](09-investigating-motion-data.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
