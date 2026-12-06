# 04 · Decisions and input checks

ECE 160 · Edition 0.6.1 · Suggested weeks 4–5 · 85–110 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (4.5)](#45-practice-and-feedback) · [Try it on your own (4.6)](#46-checker-lab-and-independent-demonstration)

**Before you start.** A box on a web page gives the program text. `Number("1.2")` turns those characters into the number 1.2. One kilohm equals 1000 ohms. In week 4 you’ll test a resistance checker. In week 5 you’ll use the same questions to check a battery limit.

**By the end.** You’ll be able to choose which inputs the checker should accept, write a guard that enforces your rule, and test the cases on its boundary. This develops O1 (design an algorithm) and O3 (investigate by writing, testing, and debugging).

## 4.1 What should the checker accept?

Two people share a meter at a parts table. One types `0` on the measurement sheet because the meter read zero. The other leaves a cell empty to finish later. Imagine you’re the next volunteer. Which entry can you use, and which part still needs measuring? The checker’s message should help you decide.

Their checker needs two inputs, the reading and its unit. Ohms and kilohms measure resistance. Multiply kilohms by 1000 to get ohms. A reading in volts answers a different measurement question. For this exercise, zero is allowed and negative resistance entries get an error message.

A **condition** is a question the program can answer true or false. For example, “Is the reading blank?” A **guard** asks that question before the calculation and can return an explanation straight away. Choosing what to do based on an answer is **selection**. Read the checker’s rules from top to bottom, stopping at the first row that fits.

| Input condition | Action |
| --- | --- |
| The value is empty or all spaces | Request a value |
| The value does not convert to a finite number, or is negative | Request a finite, nonnegative number |
| The unit is ohms | Return the number in ohms |
| The unit is kilohms | Multiply by 1000. Return ohms for a finite result or report that the conversion is too large |
| Any other unit | Report an unsupported unit |

Here a **finite** reading is a number with a limited magnitude, such as 0 or 1.2. Converting `abc` produces `NaN`, short for “not a number.” The finite-number check catches that result and infinity. Use decimal measurements for your runs. The file reader later adds rules for how a number may be written.

## 4.2 Why one passing test can miss a problem

Here’s a first set of instructions someone might write. “Read the number. If the unit is kilohms, multiply by 1000. Return the result in ohms.” They give the expected answer for 1.2 kilohms. Walk through those same words with a reading of 5 and the unit Volts. At which step could the checker notice the unit?

Here are those instructions as a **function**, a named group of steps. When the button calls `convertResistance`, `raw` holds what the user typed and `unit` holds the menu choice. `return` sends one answer back to the button and ends that call. First read this short version on paper.

~~~js
function convertResistance(raw, unit) {
  let ohms = Number(raw);
  if (unit === "kohm") ohms = ohms * 1000;
  return ohms + " ohms";
}
~~~

Write down what you think the short function would report for a blank field, for a measured zero, and for 5 with Volts selected. First try the complete working page in 4.3. Then use **Save As** to make `resistance-draft.html`. In that copy, replace the function from the line starting `function convertResistance` through its closing brace with the short version above. Keep the button code below it. Open the draft and try your three predictions. Keep this draft for 4.6.

## 4.3 Run a guarded conversion

Save the whole block as `resistance.html` and open it in a browser. The box supplies the reading and the menu supplies the unit. Select **Convert** to see the result. As you read the function, start at its first `if` and look for the first `return` your inputs will reach.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Resistance unit checker</title>
<style>
label, input, select, button { display: block; }
input, select, button { font: inherit; min-height: 2rem; margin: 0.25rem 0 0.75rem; }
</style>
<main>
<h1>Resistance unit checker</h1>
<label for="reading">Measured value</label>
<input id="reading" value="1.2">
<label for="unit">Reported unit</label>
<select id="unit">
  <option value="kohm">Kilohms</option>
  <option value="ohm">Ohms</option>
  <option value="V">Volts</option>
</select>
<button id="convert" type="button">Convert</button>
<p id="answer" role="status">Ready.</p>
</main>
<script>
function convertResistance(raw, unit) {
  if (raw.trim() === "") return "Enter a resistance.";
  const value = Number(raw);
  if (!Number.isFinite(value) || value < 0) {
    return "Use a finite, nonnegative number.";
  }
  if (unit !== "ohm" && unit !== "kohm") {
    return "Unsupported resistance unit.";
  }
  let ohms = value;
  if (unit === "kohm") ohms = value * 1000;
  if (!Number.isFinite(ohms)) return "Converted value is too large.";
  return ohms + " ohms";
}

document.getElementById("convert").addEventListener("click", function () {
  const raw = document.getElementById("reading").value;
  const unit = document.getElementById("unit").value;
  const answer = document.getElementById("answer");
  answer.textContent = convertResistance(raw, unit);
});
</script>
</html>
~~~

Expected result for the supplied 1.2 kilohms:

~~~text
1200 ohms
~~~

Trace the first guard with a field containing three spaces. `trim()` removes spaces at the ends, leaving `""`, the empty string. `===` checks whether two values match in both type and value. Here the answer is true, so the function immediately returns `Enter a resistance.` With the typed character `0`, the first answer is false. Conversion produces the number zero and the function can continue.

Read the unit guard aloud. `!==` means “is different from” and `&&` means “and.” With `V` selected, both “different from ohm” and “different from kohm” are true. With `ohm` selected, the first is false, so this guard lets the measurement through. In the number guard, `!` reverses a yes/no answer and `||` means “or.” A failed conversion or a negative value is enough to stop. Try 5 with Volts selected. The result should be:

~~~text
Unsupported resistance unit.
~~~

## 4.4 Test exactly at a boundary

In the working page, select Ohms. Before running, predict the reports for −1, 0 and 1. Type the ordinary minus sign for −1. The checker rejects the negative number, gives `0 ohms` for zero, and gives `1 ohms` for one. Now read the comparison `value < 0` as “below zero.” Your three results give you a baseline for the change you’ll try below.

The comparison direction depends on the requirement. A rover's minimum reserve of 20% accepts projected charges of 20% and 21% and rejects 19%. A cart with a maximum payload of 20 kg accepts loads of 19 kg and 20 kg and rejects 21 kg. Equality works for both examples. Which side fails depends on what the limit protects.

[![Number lines mark 19, 20, and 21. Projected charge of 20% or higher meets the minimum. Payload of 20 kg or lower meets the maximum. Both endpoints are filled.](../figures/04-minimum-and-maximum.png)](../figures/04-minimum-and-maximum.svg)

**Figure 4.1. Two limits with opposite accepted sides.** Test 19, 20, and 21 on each line. Both rules accept equality. Explain why 21 passes the reserve check and fails the payload check before you choose a comparison operator.

A blank input is a different kind of boundary. JavaScript converts an empty string to the number zero. If the program converts before checking for missing text, it can erase the distinction between an absent measurement and a genuine zero.

**Try one change you can undo.** Save the working page from 4.3 as `resistance-accepted.html`. Duplicate it as `resistance-trial.html`. A teammate suggests that requiring a positive reading would make the checker simpler. Compare the zero check within the numeric guard.

| Accepted expression | Proposed expression |
|---|---|
| `value < 0` | `value <= 0` |

Before editing, write the outputs for 2 Ω, 0 Ω, and a blank reading. Change only this expression in the trial file. Run both files on the same three inputs. The trial rejects a measured zero. Our lab allows a zero reading, so restore the working expression by copying it from the accepted file, then rerun zero and the blank. A **rollback** restores a known working version. Opening the repaired file and repeating the failing input shows that the repair reached the copy you will use.

If you delegate the edit, give the same instructions a partner would need. “In the trial file, review only the numeric guard in `convertResistance`. Use fictional readings 2, 0, and blank. Show the line you would change. Ask me before changing which readings we accept.” You can use the printed proposal above on your own.

## 4.5 Practice and feedback

**Self-check.** Imagine transcribing two meter readings. For the first, enter three spaces with Ohms selected. For the second, enter `0`. Predict both messages before running the checker in section 4.3.

**Check your result.** Spaces give `Enter a resistance.` The trim step leaves an empty string. Zero gives `0 ohms`. The character `0` records an actual value, and zero is in the allowed range. Explain what measurement would be lost if the program treated both entries as missing.

## 4.6 Checker lab and independent demonstration

**Week 4.** Open the short draft from 4.2. Pick one failing case, write the result you wanted, and add a guard in your own words and code. Run that case again alongside one that already worked. A useful lab note reads “With ___, I expected ___ and saw ___. I changed ___, then tried ___ again.” Check the missing reading, real zero, and wrong unit across your runs.

**Week 5.** Take the same method to the browser Rover. Choose projected charges just below, exactly at, and just above its minimum reserve. Predict which legs the dispatcher will accept. Compare your three predictions with the displayed decisions. [Campus Rover practice lab](../labs/campus-rover.html)

For your individual demonstration, explain a guard in ordinary language and identify the test that would fail if one comparison changed. If AI proposes a repair, predict its effect first, run your same cases, then say exactly which change you kept and why.

## 4.7 Recap and notebook practice

A guard protects a calculation by checking its inputs. A boundary test exercises the last allowed value and the neighboring cases. A valid zero and an absent measurement need different treatment.

Practise on paper or in your editor with 4.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** From 4.1 ask me for the difference between a missing value and zero. Wait for my example.
- **Trace with a tutor.** Use the decision table in 4.1 to give me a single new input. Ask which guard, if any, finishes the call.
- **Debug.** Using 4.4, give me one proposed change. Ask which stored case I would run and what would make me restore the accepted file.

[Previous · 03 Formulas and units](03-formulas-types-and-units.md) · [Weekly contents](../README.md#table-of-contents) · [Next · 05 Loops and stop rules](05-loops-and-stop-rules.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
