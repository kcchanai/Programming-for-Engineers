# 09 · Investigating motion with unevenly spaced measurements

ECE 160 · Edition 0.6.1 · Suggested weeks 11–12 · 90–115 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (9.5)](#95-practice-and-feedback) · [Try it on your own (9.6)](#96-applied-lab-and-independent-demonstration)

**Before you start.** A row pairs a time with a position. To find average velocity, divide the change in position by the time that passed. In week 11 you’ll read and check a small table. In week 12 you’ll use two sets of readings to investigate a question. The supplied page includes the file reader you need.

**By the end.** You’ll be able to ask a question about the cart, calculate an answer from its measurements, and tell the team what those measurements leave uncertain. This develops O1 (design an algorithm), O2 (translate the mathematics), and O3 (investigate with code).

## 9.1 Does the sensor have to sample once a second?

Imagine calling out a cart’s position while a classmate writes down the time. The stopwatch reads 0 s at the first observation, 1 s at the next, and 3 s at the last. A **timestamp** is the time recorded with a reading. Sketch those three marks on a line. Do the two gaps cover the same amount of time? Keep that sketch beside you when you read the graph.

Give the cart a known motion so you can check the program. Suppose it moves steadily 2 metres to the right every second, starting at 0 m when the clock reads 0 s. Multiply the velocity by the time since the start and add the starting position. At 0, 1, and 3 s the positions are 0, 2, and 6 m. Predict what a program will report if it treats every gap between rows as one second.

| Time (s) | Position (m) | Meaning |
| --- | --- | --- |
| 0 | 0 | Start of the measured interval |
| 1 | 2 | One second later |
| 3 | 6 | Two more seconds later |

[![Position-versus-time plot with samples at (0 s, 0 m), (1 s, 2 m), and (3 s, 6 m). The second horizontal gap is twice the first.](../figures/09-position-at-uneven-times.png)](../figures/09-position-at-uneven-times.svg)

**Figure 9.1. Position at three sensor readings.** A classmate reports 3 m/s after counting two gaps. Use the axis units and the endpoint readings to check that result. Predict whether moving the middle reading to (2 s, 4 m) changes the endpoint average, then test it in section 9.4.

To read the graph, start at 3 s on the horizontal time axis. Move up to the dot, then across to 6 m on the vertical position axis. Do the same for the first dot at 0 s and 0 m. The **slope** between those dots tells you how much position changed per second. Here the rise is 6 m and the time across is 3 s. Dividing gives 2 m/s. If you got 3 m/s, check what you divided by. There are two gaps between the dots, but together they span three seconds.

## 9.2 Choose the summary and its rules

An **interval** runs from one time to another. To calculate the average velocity across the whole interval, pick out the first and last rows, the **endpoints**. Keep the middle readings so someone can inspect the trip. With only one observation, you have no interval. If a timestamp repeats or goes backward, this tool reports the line so you can check the order of measurements.

Suppose the measurements instead are `(0 s, 0 m)`, `(1 s, 4 m)`, and `(3 s, 6 m)`. In the first second the cart gains 4 m. In the next two seconds it gains 2 m in all, an average of 1 m/s for that part. Giving 4 m/s and 1 m/s equal weight would give 2.5 m/s. On the stopwatch, the second part lasted twice as long. Adding the displacements and dividing by the full time gives (4 m + 2 m) ÷ 3 s = 2 m/s.

## 9.3 Run a small motion explorer

Save the full block as `motion.html` and open it in a browser. The box already holds the three rows of measurements and their header. Activate **Analyze** to check your prediction. To try other measurements, replace the text in the box, including the header, and activate **Analyze** again.

Read the code from the question you want to answer. `readSamples` takes two decimal numbers per row and returns an ordered list. For your first pass, find `summarize` and look only at the lines from `const first` through `const velocity`. With the sample on screen, the time changes from 0 to 3 s and the position from 0 to 6 m. Put those numbers in place of the names. The last line divides 6 m by 3 s. What should appear when you press **Analyze**? The complete reader is supplied so you can run this chapter by itself. It accepts ordinary decimal or scientific notation, such as `0.2` or `2e-1`.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Motion interval explorer</title>
<style>
label, textarea { display: block; margin-bottom: 0.4rem; }
textarea, button { font: inherit; }
pre { white-space: pre-wrap; overflow-wrap: anywhere; }
</style>
<main>
<h1>Motion interval explorer</h1>
<label for="data">Measurements in seconds and metres</label>
<textarea id="data" rows="5" cols="28">t_s,x_m
0,0
1,2
3,6</textarea>
<button type="button" id="analyze">Analyze</button>
<pre id="report" role="status">Ready.</pre>
</main>
<script>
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
function summarize(text) {
  let rows;
  try {
    rows = readSamples(text);
  } catch (problem) {
    return problem.message;
  }
  if (rows.length < 2) return "Need at least two observations.";
  for (let i = 1; i < rows.length; i += 1) {
    if (rows[i].time <= rows[i - 1].time) {
      return "Time must increase on line " + (i + 2) + ".";
    }
  }

  const first = rows[0];
  const last = rows[rows.length - 1];
  const elapsed = last.time - first.time;
  const displacement = last.position - first.position;
  const velocity = displacement / elapsed;
  if (!Number.isFinite(elapsed) || !Number.isFinite(displacement) ||
      !Number.isFinite(velocity)) {
    return "Interval calculation exceeds the numeric range.";
  }

  const display = ["Time (s) | Position (m)"];
  for (const row of rows) display.push(row.time + " | " + row.position);
  display.push("Elapsed " + elapsed + " s; displacement " +
    displacement + " m");
  display.push("Average velocity " + velocity.toFixed(2) + " m/s");
  return display.join("\n");
}
document.getElementById("analyze").onclick = function () {
  const text = document.getElementById("data").value;
  document.getElementById("report").textContent = summarize(text);
};
</script>
</html>
~~~

Expected output:

~~~text
Time (s) | Position (m)
0 | 0
1 | 2
3 | 6
Elapsed 3 s; displacement 6 m
Average velocity 2.00 m/s
~~~

The same number plays two tempting roles in this example. There are three measurements, so `rows.length - 1` is 2. That is the **index** of the last observation, since the three indices are 0, 1, and 2. Read the timestamp stored at index 2. It says 3 s. The **elapsed time** is therefore 3 − 0 = 3 s. The index found the row. The clock reading in that row supplied the time.

When checking time order, `i + 2` converts an observation index to its original file line. Index 0 is file line 2 because of the header. For unusually large inputs, a difference or quotient can exceed the computer’s number range. The program reports that separately.

## 9.4 Test a scientific claim and debug the tool

Begin with the printed sample. Save its report, then change *only* the middle observation from `1,2` to `2,4`. Predict which lines will change and activate **Analyze**. The middle table row changes. The summary still shows 3 s elapsed, 6 m displacement, and 2.00 m/s. The program uses the first and last rows for that calculation, so this pair of runs makes a useful comparison.

Now replace `const elapsed = last.time - first.time;` with `const elapsed = rows.length - 1;` in a practice copy. It counts two gaps for either dataset. The displayed average becomes 3.00 m/s. A regularly sampled route with times 0, 1, 2 and positions 0, 2, 4 would give 2.00 m/s with either version. Restore the timestamp calculation and retest both spacings.

Finally change the last time to equal the preceding time. With the original middle row and a last row of `1,6`, the expected result is:

~~~text
Time must increase on line 4.
~~~

**Which question did the team ask?** A classmate pushes the cart exactly 4 m down the track and 4 m back, with one turnaround. The trip takes 4 s. Try this fictional dataset in the working tool. Keep the header `t_s,x_m` and use the rows `0,0`, `2,4` and `4,0`. Predict the report first. The endpoint positions match, so displacement is 0 m and the tool reports average *velocity* of 0.00 m/s. That answers the partner asking about net motion.

A second partner needs to know how much track the wheels covered per second. With the stated path the cart travelled 8 m. Its average *speed* was 8 m / 4 s, or 2 m/s. Without the information about the path, it could have turned between observations. A third partner asks for peak speed. Many motion histories fit these three positions, so the record cannot tell us the peak. More frequent readings can improve an estimate. Explain what your sensor measures and what it could miss between readings before claiming a maximum.

**Verification** compares a program with an independently predicted result. **Model validation** asks if the chosen quantity and available observations answer the user’s physical question. Choose one of the three partners. Tell them which number you would report, or which measurement you would ask for. A one-way trip at constant positive velocity would hide the distinction between average speed and average velocity. Explain why the return trip reveals it.

## 9.5 Practice and feedback

**Self-check.** A second team measured a cart at 7 m when the clock read 10 s and at 1 m when it read 13 s. Predict the signed average velocity. In section 9.3, keep the header `t_s,x_m`, replace the measurements with the two lines `10,7` and `13,1`, then select **Analyze**.

**Check your result.** The cart moves −6 m in 3 s. The last line reads `Average velocity -2.00 m/s`. The minus sign tells the team the net motion was toward decreasing position. Explain why using the ending clock reading as the duration would change the answer.

## 9.6 Applied lab and independent demonstration

**Week 11.** Build the summary and label the units. Start with one familiar dataset and check its result by hand. Save the working file and write down the input that worked. This is the version you can return to in the next session.

**Week 12.** Pick a question your program could get wrong. One possibility is “Will counting the gaps give the same average as subtracting the timestamps?” Choose one rule for how the cart moves. Make two sets of times, one regular and one uneven, and use the same motion rule to fill in the positions. For the gap-count question, make sure at least one set has a different number of seconds and gaps. Predict a result that would show the gap count is a poor way to tell time.

Write or change the calculation in your own source. For each set, try “I changed ___. On paper I expected ___ m/s because ___. The screen showed ___.” Compare the two calculations at the first step where their values differ. Try a repeated or decreasing time as well. Repair the problem you found and repeat an earlier test. If your code already works, use the deliberate change from 9.4 in a practice copy and label it in your notes.

Hand in the runnable source, a labeled table or a labeled plot with a text description, and a short interpretation through the Lamakū assignment. Describe one thing the samples tell you and one thing you’d need more measurements to learn. If AI suggested a formula or graph, check one plotted point and one slope yourself and explain your decision.

## 9.7 Recap and notebook practice

Displacement and elapsed time use measured endpoints. Sample count alone has no unit of seconds. A good investigation varies one relevant feature, predicts the effect in advance, and states what the test leaves unresolved.

Practise on paper or in your editor with 9.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Use 9.2 to ask for the quantities and units in an interval-average velocity.
- **Trace with a tutor.** Using 9.1, change the middle timestamp and its position consistently. Ask me to predict just the summary first.
- **Debug.** Using 9.4, give me one partner’s motion question. Wait for me to choose a quantity or request a measurement before offering a hint.

[Previous · 08 Lists and data files](08-lists-and-data-files.md) · [Weekly contents](../README.md#table-of-contents) · [Next · 10 Designing an engineering tool](10-designing-an-engineering-tool.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
