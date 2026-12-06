# 07 · Functions and known answers

ECE 160 · Edition 0.6.1 · Suggested week 9 · 55–75 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (7.5)](#75-practice-and-feedback) · [Try it on your own (7.6)](#76-motion-lab-connection-and-independent-demonstration)

**Before you start.** We’re back in browser JavaScript. Sketch a track and mark 1 m and 7 m. A cart going from the first mark to the second changes position by 6 m. You’ll turn that idea into a calculation you can reuse.

**By the end.** You’ll be able to give a function one job, follow the values it receives and returns, and check its result by hand. This develops O1 (design an algorithm) and O2 (express a mathematical solution in code).

## 7.1 Put a motion calculation in one place

A volunteer marks positions on a straight track and watches a cart roll past. The checkout table needs a label telling a person which way it moved. A graph needs a number. Choose right as positive. A negative result then means the cart ended to the left of where it started. What should the calculation give both users?

At 0 s the cart is at the 1 m mark. At 2 s it is at the 7 m mark. Subtract the starting position from the ending position to get the **displacement**, 7 − 1 = +6 m. Subtract the clock readings to get **elapsed time**, 2 − 0 = 2 s. The **average velocity** is +6 m divided by 2 s, or +3 m/s. A table, a graph, and a second lab partner could all use the same calculation.

The **function** `averageVelocity` gives a reusable name to that calculation. Think of four labeled blanks on a lab sheet. Start time, start position, end time, and end position are its **parameters**.

Fill the blanks with 0, 1, 2 and 7. Those numbers are the **arguments**. The line asking the function to use them is the **caller**. That **call** sends four numbers in and gets one **return value**, the number 3. Figure 7.1 traces the trip.

## 7.2 Specify the contract before implementing it

A function’s **contract** tells you what goes in and what comes back. Give four finite lab readings in the order above, in seconds and metres. With increasing time you get a signed number in m/s. With equal or decreasing times you get `null`, meaning no interval velocity is available.

A **known answer** is one you can work out independently. A trip from 1 m to 7 m in 2 s gives +3 m/s. A cart that stays at 4 m for 2 s gives 0 m/s. Both are numbers the graph can use.

Two observations of 4 m can also fit a cart that went out and came back. Its average velocity would still be zero. If we know it travelled 1 m out and 1 m back in those 2 s, its average *speed* was 2 m divided by 2 s, or 1 m/s. [OpenStax, displacement and average velocity](https://openstax.org/books/university-physics-volume-1/pages/3-1-position-displacement-and-average-velocity) · [OpenStax, speed](https://openstax.org/books/university-physics-volume-1/pages/3-2-instantaneous-velocity-and-speed)

Equal clock readings give zero elapsed time, so you cannot divide to get a velocity. If you’re unsure whether to expect `0` or `null`, check what the clock did first.

**Give one function a job you can check.** Ask a partner or an optional coding assistant for one change. “Work on the display only. Try fictional readings in seconds and metres. Show the signed velocity and its unit. Ask me before changing what the calculation returns.” Working alone, cover the display lines in section 7.3 and sketch them yourself. Predict one number by hand, then check what travels from the calculation to the screen.

## 7.3 Run the calculation and its caller

Save this file as `velocity.html` in a plain-text editor and open it in a browser. The two calls at the bottom are two experiments using the same function.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cart interval velocity</title>
<main>
<h1>Cart interval velocity</h1>
<pre id="report"></pre>
</main>
<script>
function averageVelocity(startTime, startPosition, endTime, endPosition) {
  const elapsed = endTime - startTime;
  if (elapsed <= 0) return null;
  const displacement = endPosition - startPosition;
  return displacement / elapsed;
}

function describe(value) {
  if (value === null) return "Time must increase.";
  return value.toFixed(2) + " m/s";
}

const outward = averageVelocity(0, 1, 2, 7);
const paused = averageVelocity(1, 4, 3, 4);
document.getElementById("report").textContent =
  "Outward " + describe(outward) + "\nPaused " + describe(paused);
</script>
</html>
~~~

Expected output:

~~~text
Outward 3.00 m/s
Paused 0.00 m/s
~~~

[![Observations at 0 s, 1 m and 2 s, 7 m enter averageVelocity. The number 3 returns to outward. The separate describe function formats it as the text 3.00 m/s.](../figures/07-function-return-and-display.png)](../figures/07-function-return-and-display.svg)

**Figure 7.1. From four arguments to a number and a readout.** Follow `averageVelocity(0, 1, 2, 7)` to the number stored in `outward`, then follow `describe(outward)` to the displayed text. Which of those two values would you use in another calculation?

Follow the first call. The calculation returns the number 3 to `outward`. Then `describe(outward)` adds decimal places and a unit, returning the text `"3.00 m/s"` for the screen. Figure 7.1 shows where the number becomes text.

Suppose the cart keeps moving at +3 m/s for 4 s. Predict the change in position. In a practice copy, put this line above `</script>`.

~~~js
document.getElementById("report").textContent += "\nNext 4 s: " + (outward * 4) + " m";
~~~

Save and reload. Look for `Next 4 s: 12 m`. Keep the original two-line version for the next activity.

## 7.4 Predict the direction, then try a defect

In the first call, change the positions while keeping the times. The new call is `averageVelocity(0, 7, 2, 1)`. Leave the second call alone. Mark 7 m and 1 m on your track. Which way does an arrow from the first mark to the second point? Predict the sign before you save and reload. Compare the display with these two lines.

~~~text
Outward -3.00 m/s
Paused 0.00 m/s
~~~

The old label “Outward” now describes the wrong trip. Change it to “Return” and explain why the calculated sign was already correct. A test checks meaning as well as a displayed number.

Try a proposed display shortcut in a copy. Change `if (value === null)` to `if (!value)`. Both zero and `null` trigger the new check. Predict which original line changes. The stationary trip now gets a time error, even though two seconds passed. Restore the explicit comparison, then rerun the two trips and try equal timestamps. The calculation returned zero correctly. Which function misunderstood it?

## 7.5 Practice and feedback

**Self-check.** A cart moves from 9 m at 2 s to 3 m at 5 s. Predict the number returned by `averageVelocity(2, 9, 5, 3)` and what your lab partner will see after `describe` formats it. Try the call in the example in section 7.3.

**Check your result.** Displacement is −6 m and elapsed time is 3 s. The function returns the number −2. The message reads `-2.00 m/s`. The sign gives the direction of motion. Section 7.2 shows why another calculation can reuse the returned number before it is formatted for a reader.

## 7.6 Motion lab connection and independent demonstration

Save a practice copy. The **body** of `averageVelocity` is the set of instructions between its braces. Keep the opening line, the closing brace, and everything outside the function. Cover the worked body and write your own instructions there from the contract in 7.2.

Choose a trip that starts after zero seconds and ends at a smaller position. Predict the signed value and run your copy. If the sign surprises you, label the four numbers with their roles before changing your arithmetic. Then try equal times. Point to the line that chooses the return value and the separate line that adds the unit for the reader.

Keep the contract beside your code. The motion-data explorer will reuse this calculation. If an assistant suggests combining the calculation and display, try passing that result to another calculation. Does the next caller receive the number it needs?

## 7.7 Recap and notebook practice

The contract tells the caller what goes in and what comes back. Parameters name the roles. Arguments fill them for one trip. A numeric answer can feed a graph, a display, or another calculation.

Practise on paper or in your editor with 7.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Use 7.1 to ask for the difference between a parameter and an argument in the cart example.
- **Trace with a tutor.** Give me a case from 7.2 with different positions. Ask first for displacement and wait.
- **Debug.** Use 7.2 and 7.4 to ask me which function should handle a stationary cart and what belongs in its display.

[Previous · 06 Compiling the Python Rover](06-compile-debug-and-document.md) · [Weekly contents](../README.md#table-of-contents) · [Next · 08 Lists and data files](08-lists-and-data-files.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
