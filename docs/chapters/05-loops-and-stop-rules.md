# 05 · Loops and the first leg a rover cannot take

ECE 160 · Edition 0.6.1 · Suggested week 6 · 65–85 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (5.5)](#55-practice-and-feedback) · [Try it on your own (5.6)](#56-rover-lab-memo-and-independent-demonstration)

**Before you start.** Think of a running total on a shopping list. After one item, the total you carry into the next row is the amount you’ve spent so far. Here you’ll carry two numbers from stop to stop, battery charge and completed legs. Each leg costs a whole number of battery percentage points.

**By the end.** You’ll be able to write a loop for the route and explain why it stops at a particular leg. You’ll also design a test that exposes a wrong turn. This develops O1 (design an algorithm) and O3 (write, test, and debug a small program).

## 5.1 Can the rover skip an expensive leg?

Your student club is sending parcels along a single path. The first parcel goes to a classroom, the second to a lab farther along, and the third to a room beyond the lab. Draw an arrow for each leg. If the rover cannot reach the lab, where is the third parcel? The person waiting in the last room needs a report that reflects where the cart actually stopped.

Inputs are a starting charge, a minimum reserve, and successive leg costs. Outputs are a completed count and the final charge. Assume the starting charge and reserve are valid percentages, reserve is at most the start, and each supplied cost is positive. The browser lab checks entries as a separate step. In this chapter's small program we supply valid input values directly so we can investigate the repetition itself.

A **loop** lets you write the instructions for one leg and then use them for each cost in turn. A **counter** records how many legs the rover has finished. Suppose it has finished one leg and you are only *considering* the next. What should the counter still show? It should say one until the rover accepts another leg. The charge should also match the end of the last completed leg. A fact you can rely on each time through a loop is a **loop invariant**.

## 5.2 From a trace to the repeated steps

Start at 50% with a 20% reserve. The legs cost 10, 25 and 1 points. In the table, **candidate** means the charge you *would* have after a leg. Work from the current gauge reading. If the candidate is exactly 20%, take the leg. If it is below 20%, leave the gauge and completed count as they were and stop.

| Attempt | Before | Cost in points | Candidate | Action | Completed after | Charge after |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 50% | 10 | 40% | Take | 1 | 40% |
| 2 | 40% | 25 | 15% | Stop | 1 | 40% |

Try the trace with three slips of paper labeled 10, 25, and 1, or read the costs one at a time. After the first slip, your log says one delivery and 40% charge. The second slip gives a possible 15%, below the 20% reserve. Leave the log as it is. At that moment, what reason would there be to pick up the third slip? Write down what the dispatcher should report from the log.

## 5.3 Run the loop you traced

Save the block as `route.html` in a plain-text editor and open it in a browser. In `for (const cost of costs)`, `costs` is the whole ordered list (the **array**) and `cost` holds just the entry you are trying now. Read the indented lines between the braces as the instructions on the back of every slip. The line starting `//` is a comment for the reader. The browser goes on to the next instruction.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ordered rover route</title>
<main>
<h1>Ordered rover route</h1>
<pre id="report"></pre>
</main>
<script>
const start = 50;
const reserve = 20;
const costs = [10, 25, 1];
let charge = start;
let completed = 0;

for (const cost of costs) {
  const candidate = charge - cost;
  // Later legs are unreachable once a leg would break the reserve.
  if (candidate < reserve) break;
  charge = candidate;
  completed = completed + 1;
}
document.getElementById("report").textContent =
  "Legs completed " + completed + "\nFinal charge " + charge + "%";
</script>
</html>
~~~

Expected output:

~~~text
Legs completed 1
Final charge 40%
~~~

Try a route costing 10 points on each of three legs from the same 50% start. Predict when the loop stops and then replace the array with `[10, 10, 10]`. The third leg reaches exactly 20% and is accepted. The loop then finishes because it has consumed all the inputs. Expected output:

~~~text
Legs completed 3
Final charge 20%
~~~

Find the closing brace just above `document.getElementById("report")`. The report is *after* the loop. It runs once after a `break` or after the last cost has been processed. If the array is empty, the browser goes directly to that report with the initial charge and zero completed legs.

## 5.4 Design an investigation

Imagine a dispatcher crossing out one unaffordable leg and then reading the next delivery slip. Would either route in 5.3 expose the mistake? In a copy, replace `break` with `continue`. A `break` goes directly to the report after the loop. A `continue` skips the rest of this leg and asks for the next cost. Predict the two reports, then run the changed copy.

[![A route starting at 50% costs 10, 25, then 1 point. The second leg is blocked. The stop rule reports one leg and 40%. The defective skip rule reports two and 39%.](../figures/05-rover-stop-or-skip.png)](../figures/05-rover-stop-or-skip.svg)

**Figure 5.1. Stopping the route or skipping a leg.** With a 20% reserve, the rover reaches A with 40% charge. The next leg would leave 15%. Trace what `break` does at A, then follow what `continue` makes the program count. Which reported delivery is physically unreachable?

The three equal costs still finish at 20%. In the first route the altered program tries the cheap last leg, reports two completed legs, and finishes at 39%. The error is in the decision to examine another leg. The subtraction on the last leg is arithmetically correct.

**Choose between two dispatch plans.** You have now seen a stop rule and a skip rule. Sketch the one you would approve for connected stops. Design one route of your own that could tell the drafts apart, and put its expected result on a test card before trying it.

Add two comparison routes to the card. From 30% with a 20% reserve and one 10-point leg, both drafts report one leg and 20%. From 40% with the same reserve and costs of 5, 30 and 1 points, the rover reaches the first stop with 35%. The stop rule reports **one leg and 35%**. The skip rule counts a leg whose starting point the rover never reached and reports **two legs and 34%**.

Run both copies with the two comparison routes, then with the one you designed. Restore the stop rule and repeat the tests. If your own route gives the same answer in both copies, keep that observation. Look at the cost immediately after the blocked leg and decide whether changing it could separate the two reports. Save your test card for the Python build.

## 5.5 Practice and feedback

**Self-check.** At 45% charge with a reserve of 20%, try the leg costs `[8, 19, 2]` in section 5.3. Mark the last stop where your parcel could be delivered. Predict both the number of completed legs and the final charge before running the example.

**Check your result.** Only the first leg runs, leaving 37%. The second leg would leave 18%, so the route ends there. The low cost of the third leg never enters the decision. A counter that already reads two at the stop has counted an attempted leg as a completed one.

## 5.6 Rover lab, memo, and independent demonstration

Cover the worked loop. Write **pseudocode**, a plan in your own words that you could follow by hand. Start with “When I receive the list of costs, I …” Describe the starting charge and count, what you ask for each leg, when you stop, and which values you report. Walk through an empty route on paper.

1. Make a fresh `route.html` in a separate folder. Copy the page tags and the output area from 5.3. Inside `<script>`, keep only the three input lines for `start`, `reserve`, and `costs`. Write the rest from your plan.
2. Test a normal route, one ending exactly at reserve, a blocked middle leg, and an empty array. Record both count and charge. For a route of your own, choose one to eight whole-number costs from 1 to 100 points each and compare your program with rule B in the practice lab.
3. Trace a fresh route supplied by a partner or invented after your first tests. Point to where your program receives input, stores a value, makes a choice, repeats, and produces output. [Campus Rover practice lab](../labs/campus-rover.html) · [Verification memo](../labs/campus-rover-memo.html)

Try a new request from dispatch. Alongside the count and charge, report the number of the first blocked leg, counting from 1, or the word `none` if no leg was blocked. Design the change yourself. Starting at 40% with a 20% reserve and costs `[5, 30, 1]` should give `First blocked leg 2`. Predict a case where the first leg is blocked, then compare an empty route with a route whose legs all fit. Explain when your program decides what to report.

In the verification memo, name the first place your prediction and the program took different paths. Record what you changed, a previous case you reran, and one limit of the battery model. If your original worked, use the deliberate change in 5.4 and label it as a practice fault. A fixed cost per leg ignores terrain, for example. If you used AI, include your own prediction, the actual result, and how those led you to accept or change its suggestion.

Keep your equality and blocked-leg predictions. In chapter 06 you will use them to check the same dispatch rule after compiling the Python Rover. Each prediction is about the route and can be checked in either language.

## 5.7 Recap and notebook practice

A loop visits inputs in order. The counter and stored charge describe completed work. A stop condition governs which inputs are reached, and an invariant tells you whether the state still has the intended meaning.

Practise on paper or in your editor with 5.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Use 5.1 to ask what the counter measures. Wait while I explain it in my own words.
- **Trace with a tutor.** Using 5.2, ask for one row of a new route and then decide whether another leg can be attempted.
- **Debug.** Use 5.4 to propose two dispatch behaviors. Wait for my distinguishing route and ask how I checked the expected charge.

[Previous · 04 Decisions and input checks](04-decisions-and-input-checks.md) · [Weekly contents](../README.md#table-of-contents) · [Next · 06 Compiling the Python Rover](06-compile-debug-and-document.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
