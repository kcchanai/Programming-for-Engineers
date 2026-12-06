# 03 · Turning a formula into a program

ECE 160 · Edition 0.6.1 · Suggested week 3 · 70–90 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (3.5)](#35-practice-and-feedback) · [Try it on your own (3.6)](#36-lab-connection-and-independent-demonstration)

**Before you start.** You can do this circuit problem with the drawing, paper, and a browser. The few electrical ideas you need appear in 3.1. If you’re new to formulas, begin by following the two meter leads in the picture. You’ll do the arithmetic once before you put it into code.

**By the end.** You’ll be able to turn a meter question into a formula, put it into JavaScript, and check the answer with the drawing and a hand calculation. This builds O1 (design an algorithm) and O2 (translate mathematics into steps a computer can follow).

## 3.1 Where is the output voltage measured?

Imagine labeling a sensor board for a student showcase. A volunteer asks, “What should the meter read between these two points?” A **resistor** limits electric current, the flow of charge. Resistance is measured in **ohms**, written Ω. A label of 1 kilohm (1 kΩ) means 1000 Ω. A **voltmeter** tells you the voltage between two points. The unit is a volt, written V. Its two wires, called *leads*, each touch one of those points.

Follow the path from the supply through the upper resistor and then through the lower resistor to the point marked 0 V. The place where the resistors meet is the **midpoint**. Touch the positive lead there and the common lead at 0 V. The two leads span the lower resistor. “Midpoint” names that connection. With equal resistors its voltage is halfway to the supply.

[![A 9 V source feeds an upper 2 kΩ and a lower 1000 Ω resistor in series. The positive meter lead touches their midpoint and the common lead touches 0 V.](../figures/03-voltage-divider-and-probes.png)](../figures/03-voltage-divider-and-probes.svg)

**Figure 3.1. Which voltage does the meter read?** Predict the reading on the blank meter. Trace the path between its two probes to choose the resistance that belongs on top of the fraction, the numerator. Then decide where the probes would go to measure a positive 6 V. Check both voltage drops in section 3.2.

Picture the two resistors connected end to end in one path. That arrangement is called **in series**, and the same current flows through both. Our model assumes a steady positive supply, two positive resistances, and a meter that draws no current. Under these assumptions, the lower resistor gets the same share of the voltage as its share of the total resistance.

In words, output voltage = supply voltage × lower resistance ÷ (upper resistance + lower resistance). Start by asking what share of the total resistance lies below the midpoint. Write both resistances in ohms before adding. Ohms divided by ohms gives a fraction with no unit. Multiplying the supply voltage by that fraction gives a voltage between zero and the positive supply.

## 3.2 Do the arithmetic before writing code

For a 10 V supply, an upper resistor of 1 kΩ, and a lower resistor of 1000 Ω, convert the upper value to 1000 Ω. The lower fraction is 1000 divided by 2000, or one half. Half of 10 V is **5 V**.

For the 9 V supply in the drawing, keep all the resistance labels in ohms on one line. The upper resistor is 2 kΩ, or 2000 Ω. Add the lower 1000 Ω to get 3000 Ω in all. The part between the meter leads is 1000 of those 3000 Ω, or one third. One third of 9 V is **3 V**. If you predicted 6 V, keep that number. It is the drop across the upper resistor. Move the leads on the drawing to show which question your 6 V answered.

There is another way to check. Ohm’s law gives current = voltage ÷ resistance. Here 9 V ÷ 3000 Ω = 0.003 amperes (A). Multiply that current by each resistance to find its voltage drop. The drops are 6 V above and 3 V below, which add to 9 V. To measure a positive 6 V, put the positive lead on the supply end and the common lead on the midpoint. [OpenStax, resistors in series](https://openstax.org/books/university-physics-volume-2/pages/10-2-resistors-in-series-and-parallel)

Follow what happens to the upper resistor’s label on its way into the program. Each step answers a different question.

| Question | Result for the upper resistor |
| --- | --- |
| What would the partner write for the upper resistance in kΩ? | The text `"2"` |
| What number do those characters represent? | `Number("2")` gives the number 2, still measured in kΩ |
| What resistance can we add to 1000 Ω? | `2 * 1000` gives 2000 Ω |

JavaScript uses `*` for multiplication and `/` for division. The line that computes `lowerFraction` divides lower ohms by total ohms. The next line multiplies the supply by that share. You have already run those two steps on paper.

## 3.3 Run the divider

Save the complete block as `divider.html` in a plain-text editor and open it in a browser. The three quoted values near the top are the readings someone might type into a form. Start with them as printed. In later runs, change just those values, using a positive supply and two positive resistances. Section 3.5 tries an input outside the model so you can see what the program does.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ideal voltage divider</title>
<main>
<h1>Ideal voltage divider</h1>
<pre id="answer"></pre>
</main>
<script>
const supplyText = "10";
const upperKohmsText = "1";
const lowerOhmsText = "1000";

const supplyVolts = Number(supplyText);
const upperOhms = Number(upperKohmsText) * 1000;
const lowerOhms = Number(lowerOhmsText);
const totalOhms = upperOhms + lowerOhms;
const lowerFraction = lowerOhms / totalOhms;
const midpointVolts = supplyVolts * lowerFraction;

document.getElementById("answer").textContent =
  "Total resistance " + totalOhms + " ohms\n" +
  "Midpoint voltage " + midpointVolts.toFixed(2) + " V";
</script>
</html>
~~~

Expected output under the heading:

~~~text
Total resistance 2000 ohms
Midpoint voltage 5.00 V
~~~

`Number(...)` converts numeric text to a number. A **type** tells the language what operations mean for a value. For example, `"2" + "3"` joins text to give `"23"`, while `2 + 3` adds numbers to give 5. `toFixed(2)` formats the final number for display with two decimal places. Keep numerical values unrounded during the calculation. The display precision alone tells us nothing about instrument accuracy.

## 3.4 Predict a change and find a plausible error

Before editing, trace the unequal case in 3.2 into four boxes on paper: upper ohms, lower ohms, total ohms, output volts. Change the three input strings to `"9"`, `"2"`, and `"1000"`, save and reload. The expected output is:

~~~text
Total resistance 3000 ohms
Midpoint voltage 3.00 V
~~~

In a copy, change only the numerator of `lowerFraction` from `lowerOhms` to `upperOhms`. Predict both runs, then try them. The equal-resistor test still gives 5.00 V. The unequal one now gives 6.00 V. Restore the numerator and rerun both. Explain why the first test was too symmetrical to reveal the defect.

If your answer surprises you, let the browser show a value from the middle of the calculation. In a practice copy with the 9 V supply and the 2 kΩ upper resistor, insert the following line immediately above `</script>`.

~~~js
document.getElementById("answer").textContent += "\nUpper resistor " + upperOhms + " ohms";
~~~

Here `+=` appends text to the existing report, and `\n` starts a new line. Save and reload. The last line should read `Upper resistor 2000 ohms`. If it shows 2 ohms, check where the code converts kilohms to ohms. If it shows 2000, you can move on to the lower resistor’s share. Remove the temporary display once you have located the step you wanted to check.

**Check the calculation and the measurement.** Keep the 9 V supply. Predict what happens if you double *both* resistors. First enter 2 kΩ above and 1000 Ω below by editing the three input strings in section 3.3. Next enter 4 kΩ and 2000 Ω. Record your predictions on paper before opening the page. The lower fraction goes from 1000/3000 to 2000/6000, still one third. Expect 3.00 V at the midpoint on both runs. Save those two input sets and their expected voltage so you can repeat the check after an edit.

A program using the upper resistor in the numerator would also give an unchanged voltage when both resistors double. Checking the *value* against 3 V catches that error. This is **verification**. You ask whether the calculation follows the rule. **Model validation** asks whether the rule describes the situation we care about. Ask your partner where both meter leads touch and whether another device draws appreciable current from the midpoint. The ideal divider here assumes negligible current into the meter and no other load. A correct program can answer the wrong measurement question.

## 3.5 Practice and feedback

**Self-check.** Start with the original 10 V supply and 1 kΩ upper resistor in section 3.3. Change only the lower resistor’s text to `"0"`. Predict the reading, reload, and decide whether you would use the result to approve the sensor board.

**Check your result.** The display reads `Total resistance 1000 ohms` and `Midpoint voltage 0.00 V`. The arithmetic uses a zero lower fraction. The model in section 3.1 assumes two positive resistances. A result can follow from the code even when an input falls outside the model.

## 3.6 Lab connection and independent demonstration

First choose an unequal pair of resistors, predict the meter reading on paper, and run the forward calculator. Keep the input, units, hand result, and observed output together. The forward question starts with the two resistors and finds a voltage. Your partner’s next question starts with a desired voltage and asks which resistor to pick.

**Independent design task.** Your lab partner has a supply and an upper resistor and wants to choose the lower resistor for a target voltage. Try the question on paper first. Write the target between zero and the supply, mark the lower resistance as the unknown, and give it the unit Ω.

Now solve for that unknown. If rearranging the formula feels rusty, begin with `target × (upper + lower) = supply × lower`. Multiply out the left side. Look for the two terms containing `lower` and bring them to the same side. You can check the result with the known circuit below.

In a fresh copy of the page, keep the heading and output area. Inside `<script>`, name the supply voltage, the target voltage, and the upper resistance. Write your own steps to compute and display the lower resistance in ohms.

Try the 9 V supply, 3 V target, and 2000 Ω upper resistor. Section 3.2 gives you an independent check on the required lower resistor. Choose a second target, predict your answer, and put the resistance your code returns back into the forward calculator. Explain why a target equal to the supply falls outside this model. Save your equation, runnable source, and both checks.

## 3.7 Recap and notebook practice

A model states its physical assumptions. Unit conversion gives comparable quantities. Type conversion makes the intended computation possible. A known answer comes from a calculation you can justify independently of the program.

Practise on paper or in your editor with 3.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Use 3.1 to ask which resistance determines the numerator and why.
- **Trace with a tutor.** From 3.2, give me a new unequal pair and wait for the converted values before asking for the voltage.
- **Debug.** Use 3.4 to let me distinguish a wrong numerator from a change in measurement setup. Ask which evidence would settle my choice.

[Previous · 02 Tracing a Rover route](02-tracing-rover-state.md) · [Weekly contents](../README.md#table-of-contents) · [Next · 04 Decisions and input checks](04-decisions-and-input-checks.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
