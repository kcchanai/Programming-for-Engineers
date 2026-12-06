# 02 · Tracing a Campus Rover route

ECE 160 · Edition 0.6.1 · Suggested week 2 · 50–65 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (2.5)](#25-practice-and-feedback) · [Try it on your own (2.6)](#26-lab-connection-and-independent-demonstration)

**Before you start.** A reading goes into a program and a result comes out. Draw a box for each on paper. You can work through the first route that way. When you reach 2.3, open the supplied file in a browser, or save the printed example as you did in chapter 1.

**By the end.** You’ll be able to trace a route one leg at a time and explain the first place a report disagrees with the dispatcher’s rule. That uses inputs, choices, and stored values to build an algorithm (O1).

## 2.1 Which charge belongs in the log?

Imagine sending a small cart with a box of cables from a campus workroom to a classroom, then to the next room. Each trip between stops is a **leg**. You’re the dispatcher, the person deciding whether the cart can reach the next stop. The **reserve** is the charge you want left in the battery. A trip costs **percentage points**. Spending 10 points from a 60% charge leaves 50%. Sketch two rooms of your choice and an arrow for each leg. A borrower waiting for the cables wants to know how far the cart will get.

The dispatcher wants two outputs: the number of legs actually completed and the remaining charge. The rover visits legs in order. It may take a leg if its charge *after* the leg would be at least the reserve. At the first unaffordable leg, it stops in place. These written rules are the **specification** you’ll check the program against. A cheap leg later in the route cannot be reached by skipping the blocked one.

An **algorithm** is a sequence of steps that solves a class of problems. Here is this one in everyday language. Start the completed count at zero. For the next leg, subtract its cost on scratch paper. If the result is below the reserve, stop. Otherwise copy the result into the battery log, count the leg, and try the next one. Finally report the count and the logged charge.

**Ask the dispatcher before writing the loop.** “Keep some charge for the return” leaves two decisions open. Can a leg finish exactly at the reserve? If one leg is too costly, can the rover start the following leg from where it is now? For this route the dispatcher allows equality. Each leg starts where the previous one ends. A blocked leg therefore ends the trip. In your own words, complete “The dispatcher can count a delivery when …” and “The rover must stop when …”. Use those statements to judge a proposed route report.

## 2.2 A hand trace keeps two numbers separate

Try this with two spaces on a piece of paper. Label one “on the gauge now” and the other “if we go.” Write the starting charge in the first space. Subtract the leg cost in the second. Only copy that result back to the first space if the rover can take the leg. If the rover stays put, which space still tells you what the gauge reads?

The charge and completed count are the **state**, the information that carries over to the next leg. A **variable** gives one of those values a name. An **assignment** stores a value under that name. A **trace** is a written record of the steps, in the order the program takes them. The last column of the table is your “on the gauge now” space.

Start at 60% with a 20% reserve. Here’s how to read the first row. Start at “Charge before,” subtract the cost, and write your possible answer under “Projected charge.” Then decide whether to copy it into “Stored charge after.” Try just the second row yourself before comparing it with the table.

| Leg | Charge before | Cost in points | Projected charge | Decision | Stored charge after |
| --- | --- | --- | --- | --- | --- |
| 1 | 60% | 10 | 50% | Take the leg | 50% |
| 2 | 50% | 15 | 35% | Take the leg | 35% |

Read the table as a sequence. On leg 1, 60 minus 10 gives 50. Because 50 is at least 20, assign 50 to the stored charge. Leg 2 therefore starts at 50. Two legs are complete and 35% remains. On this route both decisions succeed, so a mistake that charges the rover for a rejected leg would stay hidden.

## 2.3 Run the trace reader

Save the block as `trace.html` and open it in a browser. This page runs as soon as it opens. The three inputs are written into the file. Find `start`, `reserve`, and `costs` just below `<script>`. The brackets in `[10, 15]` hold an **array**, an ordered list. Here the first trip costs 10 points and the next costs 15. To try a different route, edit the list in the file, save it, and reload the browser tab.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rover route trace</title>
<main>
<h1>Rover route trace</h1>
<pre id="log"></pre>
</main>
<script>
const start = 60;
const reserve = 20;
const costs = [10, 15];
let charge = start;
let completed = 0;
const lines = [];

for (const cost of costs) {
  const projected = charge - cost;
  if (projected < reserve) {
    lines.push("Stop at " + charge + "%; projected " + projected + "%");
    break;
  }
  charge = projected;
  completed = completed + 1;
  lines.push("Take leg " + completed + "; charge " + charge + "%");
}
lines.push("Completed " + completed + "; remaining " + charge + "%");
document.getElementById("log").textContent = lines.join("\n");
</script>
</html>
~~~

Follow one trip in the code. The `for` line takes the next entry from `costs` and calls it `cost`. On the first trip, `charge - cost` means 60 − 10. The `if` asks “Is 50 below 20?” The answer is false, so the browser passes over the instructions inside that `if` and reaches `charge = projected`. Then `completed = completed + 1` reads the old count, 0, adds 1, and writes back 1. If the answer had been true, `break` would have ended the loop before either update.

The names `charge` and `completed` start with `let` because the program will store new values under those names. A name introduced with `const` keeps pointing to the value it was given wherever that name is available. For example, `lines` keeps pointing to the same list even as `lines.push(...)` adds messages to it. The loop gives each new pass its own `cost`, first 10 and then 15. At the end, `join("\n")` puts each message on its own display line. Compare the first two lines with your paper trace.

~~~text
Take leg 1; charge 50%
Take leg 2; charge 35%
Completed 2; remaining 35%
~~~

[![The rover is parked at A after a 12-point leg. A 28-point leg toward B is blocked, with a 4-point leg to C beyond it. Two blanks ask for projected and stored charge.](../figures/02-rover-projection-and-log.png)](../figures/02-rover-projection-and-log.svg)

**Figure 2.1. Projected charge and the dispatch log.** The rover starts at 55% with a 20% reserve. Its three legs cost 12, 28, and 4 percentage points. At A, what charge would the next leg leave, and what charge should dispatch record? Compare your two numbers with the run below.

Try a route that stops. Change `start` to 55 and `costs` to `[12, 28, 4]`. Keep the reserve at 20. Predict all the output lines before you save and reload. If you need a hint, calculate the second projection from the charge *after* leg 1. Check your result:

~~~text
Take leg 1; charge 43%
Stop at 43%; projected 15%
Completed 1; remaining 43%
~~~

If you wrote 15% as the final gauge reading, you’ve already done the subtraction correctly. Go back to the decision on leg 2. The rover stayed at A, so which number belongs in the log? Explain why both 15% and 43% appear on the screen.

## 2.4 Find the first wrong decision

Read `projected < reserve` aloud as “the projected charge is less than the reserve.” Now read `projected <= reserve` as “less than or equal to.” At 19% both stop a rover with a 20% reserve. At 21% both let it go. What do the two questions say at exactly 20%? A value right at the point where the rule can change is a **boundary**.

Design a test that distinguishes the rules. Try start 30, reserve 20, and one leg costing 10. Record your prediction, run the original, and only then try the changed comparison in a separate copy. Compare the first decision line. Restore the original and repeat the normal route. A **regression test** reruns a previously working case after a change. In your explanation, name the input that exposed the error and the word in the requirement that settles it.

## 2.5 Practice and feedback

**Self-check.** The Rover has 35% charge and a 20% reserve. Its next two legs would cost 16 and 1 percentage points. On paper, write the charge you expect the gauge to show when dispatch stops. Change `start` and `costs` in section 2.3 and compare the log.

**Check your result.** The first proposed leg would leave 19%, below the reserve. The Rover stays put with 35% charge and completes zero legs. The second cost never comes up. Point to the line in section 2.3 that prevents a proposed charge from becoming the stored charge.

## 2.6 Lab connection and independent demonstration

A **verification memo** is a short record of what you predicted, what you tried, and what happened. In the local practice lab use the route already in the boxes. Write your prediction, then select **Test route** with **A · Require charge above reserve**. Switch to **B · Allow charge at reserve** and run the same route. Find the first row where the decisions differ. Record the input, prediction, and actual result in the memo. Explain which decision matches the dispatcher’s words. Save and reopen the completed HTML, or use the same headings in a plain-text file. Use fictional inputs. [Campus Rover practice lab](../labs/campus-rover.html) · [Verification memo](../labs/campus-rover-memo.html)

Independently invent a route where the second leg is blocked and a cheap third leg follows. Give another person enough detail to reproduce the run. Explain what is known about the rover's stored charge at the moment it stops. If AI suggests a fix, keep your original prediction, test its suggestion yourself, and describe what you kept or changed and why.

## 2.7 Recap and notebook practice

A **projection** is a possible next value. The **stored state** is what later steps actually use. A **boundary** is where a decision changes. A trace is most informative when its rows show both the decision and the stored value.

Practise on paper or in your editor with 2.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Use 2.2 to ask when a projected value becomes stored state. Wait for my answer before showing the reverse side.
- **Trace with a tutor.** Give me a new two-leg route using 2.1. Ask only for the first row, then choose the next question from my reasoning.
- **Debug.** Use 2.1 and 2.4 to let me ask a dispatch question and choose a test on which the two rules disagree.

The original Campus Rover pilot supplies the battery-reserve rule. The trace reader and its runs are examples created for this book.

[Previous · 01 The first browser program](01-source-to-first-run.md) · [Weekly contents](../README.md#table-of-contents) · [Next · 03 Formulas and units](03-formulas-types-and-units.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
