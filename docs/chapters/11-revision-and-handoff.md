# 11 · Revising a tool and handing it to another person

ECE 160 · Edition 0.6.1 · Suggested weeks 15–16 · 75–95 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (11.5)](#115-practice-and-feedback) · [Try it on your own (11.6)](#116-capstone-handoff-and-individual-explanation)

**Before you start.** When you work on your own project, bring your first version and your instructor’s feedback. The cart example below supplies its own starting point. In the worked example, positive and negative forces point in opposite directions. In your own project you’ll choose one change, then repeat an earlier test to see if a result you relied on still works. That repeated check is a **regression test**.

**By the end.** You’ll be able to use feedback to improve one behavior, test it and an earlier case, and hand someone files they can run on their own. Your investigation and revision provide evidence for O3 (write, test, and debug).

## 11.1 What does “close enough to balanced” mean?

A lab partner tries two opposing pulls and sees a small net force left on the screen. “Is that close enough to zero for our test?” You need two details before you can answer.

Imagine taking over at a campus demo. Someone leaves a tool, a quick-start, and one test result. You need to decide how close a reading must be to zero and whether the instrument can record a difference that small. Here are the two ideas you’ll use.

- **Resolution** is the smallest step the instrument records. For this worked example, that step is 0.01 N. Both `0.3` N and `0.30` N mean 30 of those steps.
- **Tolerance** is how far the net force may be from zero and still pass *this test*. The user chooses it. With a tolerance of 0.5 N, a net of either +0.5 N or −0.5 N is allowed. A net of −0.75 N is too far from zero.

Picture zero at the center of a number line. How far must you travel to get back to zero from −0.5? Half a newton. The answer is also half a newton from +0.5. That distance is the **magnitude**, which the program gets using absolute value. First add the forces with their signs, then find the magnitude of the total. Compare it with the tolerance. A filled dot at each end of the band in Figure 11.1 means equality passes.

## 11.2 Choose tests before revising

The partner’s pulls are +8 N, −3 N, and −5.5 N. Cover the decisions in the table. After the first two pulls the net is +5 N. The last pull takes it past zero to −0.5 N. With the forces held fixed, what will change when the partner narrows the allowed tolerance from 0.5 N to 0.25 N? Also keep an old case handy. The pulls +8, −3, and −5 N sum to zero and should pass even with a tolerance of zero.

[![With a net force of −0.5 N, the test point falls on the closed endpoint of the ±0.5 N band and outside the narrower ±0.25 N band. The axes share a scale.](../figures/11-net-force-tolerance-bands.png)](../figures/11-net-force-tolerance-bands.svg)

**Figure 11.1. One net force under two tolerances.** The pulls of +8, −3, and −5.5 N give the same net on both lines. Follow −0.5 N from one band to the other. Which acceptance decision changes? Use −0.75 N to check the outside of the wider band.

| Behavior to preserve or change | Test | Expected decision |
| --- | --- | --- |
| Previously balanced | Net 0 N, tolerance 0 N | Within tolerance |
| Negative boundary | Net −0.5 N, tolerance 0.5 N | Within tolerance |
| Positive boundary | Net +0.5 N, tolerance 0.5 N | Within tolerance |
| Outside the chosen band | Net −0.75 N, tolerance 0.5 N | Outside tolerance |
| Invalid request | Negative tolerance | Explain the input error |

## 11.3 Run and inspect the revision

On paper, 0.10 N and 0.20 N add to 0.30 N. That should pass a tolerance of 0.30 N. If you try ordinary `0.1 + 0.2` in JavaScript, you get `0.30000000000000004`. The computer stores many decimals as approximations in its binary number system. Your arithmetic on paper still holds. For this instrument we can choose a way to store the readings that makes the boundary behave as the user expects. [ECMAScript number representation](https://tc39.es/ecma262/multipage/ecmascript-data-types-and-values.html#sec-ecmascript-language-types-number-type)

Think of adding 10 cents and 20 cents as whole counts of a penny. You can do the same with this instrument’s smallest unit. Call one hundredth of a newton a **tick**. Read 0.10 N as 10 ticks and 0.20 N as 20 ticks. The sum is exactly 30 ticks. A tolerance of 0.30 N is also 30 ticks, so the boundary passes. The screen can still give the result in newtons.

Save the full source as `balance.html` and open it in a browser. Enter forces and a tolerance in newtons and activate **Evaluate**. Use decimal notation with up to two digits after the point, such as `-5.50`. A finer reading such as `0.005` gets an input message because this model records hundredths.

For your first reading of the code, start at `evaluateBalance`. Find where `readTicks(part)` converts one signed reading and `net += force` adds it to the total. Then look for `Math.abs(net) <= tolerance`, the question that decides whether the total is close enough to zero. The two smaller functions handle converting the written digits and formatting the final answer. You can test the decision before working through those helpers.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Force balance with tolerance</title>
<style>pre { white-space: pre-wrap; overflow-wrap: anywhere; }</style>
<main>
<h1>Force balance with tolerance</h1>
<label for="forces">Signed forces in N, separated by commas (up to two decimal places)</label>
<input id="forces" value="8,-3,-5.5">
<label for="tol">Permitted magnitude in N (up to two decimal places)</label>
<input id="tol" value="0.5">
<button id="run" type="button">Evaluate</button>
<pre id="report" role="status">Ready.</pre>
</main>
<script>
// Convert the written digits directly to hundredths of a newton.
function readTicks(raw) {
  const token = raw.trim();
  if (!/^[+-]?(?:\d+(?:\.\d{0,2})?|\.\d{1,2})$/.test(token)) return null;
  const [whole, fraction = ""] = token.split(".");
  const ticks = Number(whole + fraction.padEnd(2, "0"));
  if (!Number.isSafeInteger(ticks)) return null;
  return ticks;
}

function formatNewtons(ticks) {
  const digits = String(Math.abs(ticks)).padStart(3, "0");
  const sign = ticks < 0 ? "-" : "";
  const whole = sign + digits.slice(0, -2);
  const fraction = digits.slice(-2).replace(/0+$/, "");
  if (fraction === "") return whole;
  return whole + "." + fraction;
}

function evaluateBalance(rawForces, rawTolerance) {
  const tolerance = readTicks(rawTolerance);
  if (tolerance === null || tolerance < 0) {
    return "Enter a nonnegative tolerance in N with up to two decimal places, within the safe range.";
  }
  let net = 0;
  for (const part of rawForces.split(",")) {
    const force = readTicks(part);
    if (force === null) return "Use a force in N with up to two decimal places, within the safe range.";
    net += force;
    if (!Number.isSafeInteger(net)) return "Net force is too large.";
  }
  let status = "Outside tolerance";
  // Net and tolerance are in ticks. Both endpoints belong to the band.
  if (Math.abs(net) <= tolerance) status = "Within tolerance";
  return "Net " + formatNewtons(net) + " N\n" + status;
}
document.getElementById("run").onclick = function () {
  const forces = document.getElementById("forces").value;
  const tolerance = document.getElementById("tol").value;
  const report = document.getElementById("report");
  report.textContent = evaluateBalance(forces, tolerance);
};
</script>
</html>
~~~

Follow the default entries through the program. `readTicks` splits the text `"-5.5"` into `"-5"` and `"5"`. It pads the fractional part to `"50"`, joins the digits, and converts `"-550"` to the signed number −550. One newton contains 100 ticks, so −550 ticks means −5.50 N.

The running sum goes from 0 to +800, then to +500, then to −50 ticks. At tolerance 0.5 N, the decision compares 50 with 50 and accepts equality. Finally `formatNewtons` expresses −50 ticks as `-0.5` for the report. That line still tells the partner which way the net force points.

Expected output with the default entries:

~~~text
Net -0.5 N
Within tolerance
~~~

Change the tolerance alone to 0.25. Predict which line should change, then run.

~~~text
Net -0.5 N
Outside tolerance
~~~

Try the nearest readings on either side of the positive endpoint. Keep the tolerance at `0.50` N and enter `0.49`, `0.50`, and `0.51` as three separate single-force runs. Predict which one first falls outside. Run them and explain the answer using ticks.

A teammate proposes replacing `Math.abs(net) <= tolerance` with `net <= tolerance`. Predict what that line would do with −0.75 N at a tolerance of 0.50 N. Keep your prediction for the trial below.

**Review a proposed release.** Save two copies of the working page, `balance-accepted.html` and `balance-trial.html`. In both, put this test panel just above `</script>`. It prints one result per case when the page opens. Each row holds two inputs and your expected message. The `\n` starts its second line. Add one new row with a result you predicted yourself.

~~~js
const cases = [
  ["8,-3,-5", "0.50", "Net 0 N\nWithin tolerance"],
  ["-0.50", "0.50", "Net -0.5 N\nWithin tolerance"],
  ["-0.75", "0.50", "Net -0.75 N\nOutside tolerance"],
];
const checks = document.createElement("pre");
document.body.append(checks);
for (const [forces, tolerance, expected] of cases) {
  const observed = evaluateBalance(forces, tolerance);
  const result = observed === expected ? "PASS" : "FAIL";
  checks.textContent += result + " " + forces + "\n";
  if (observed !== expected) {
    checks.textContent += "Expected " + expected + "\nGot " + observed + "\n";
  }
}
~~~

Check that the three supplied cases say `PASS`. Make the proposed one-line change in the trial file and refresh. Both positive and negative forces still add correctly. Compare the two files on −0.75 N. The trial compares −75 with +50 and reports `Within tolerance`. The failing row tells the author why the change needs repair. Restore the accepted line and rerun the cases. Which file would you hand off, and which result supports your choice?

## 11.4 Write a quick-start that someone can use

A **handoff** lets the next person reproduce a result after you’ve gone home. Give them the filename, what opens it, the inputs and units, the action to take, and the output to expect. Add one limit of the model. For compiled work, give the compiler version and build command too.

Here is a complete short HTML quick-start for the example above. Save it beside `balance.html` as `quick-start.html`. Open it and follow its instructions from a fresh browser tab.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Run the force balance example</title>
<main>
<h1>Run the force balance example</h1>
<p>Open <a href="balance.html">the force balance tool</a> in a browser.</p>
<p>Positive force points right. Enter 8,-3,-5.5 in newtons and a permitted
magnitude of 0.5 N. Activate Evaluate.</p>
<p>Expect a net of -0.5 N and the message “Within tolerance.”</p>
<p>This checks pushes and pulls along one line. Predicting whether the cart turns would also require knowing where each force acts.</p>
</main>
</html>
~~~

Put `balance.html` and `quick-start.html` in a fresh folder. Open the quick-start first and follow its link. You can try this alone or invite someone else. If the link fails, check both filenames and their folder. A **release note** tells the next reader what changed. For example, “The tool now accepts 0.01 N steps. A net of −0.5 N passes at 0.5 N tolerance, and the old zero-net case still passes.”

## 11.5 Practice and feedback

**Self-check.** A teammate wants to check the edge of a 0.50 N tolerance band. Set the tolerance to `0.50` and enter a single force of `-0.50` N. Predict the decision and select **Evaluate**. Repeat with `-0.51` N. Which measurement first falls outside?

**Check your result.** The first run gives `Within tolerance`, the second `Outside tolerance`. Their magnitudes are 50 and 51 hundredths of a newton. The boundary includes exactly 50. Give the teammate both inputs and both expected decisions so they can reproduce the distinction.

## 11.6 Capstone handoff and individual explanation

**Week 15.** Read the feedback on your first version. Choose one comment you can turn into a test. For example, if a reader says “I can’t tell which way the net force points,” write the input they tried and the words you want them to see. If you’re unsure what a comment means, ask your instructor about that one result. Keep a working copy, revise your tool, rerun the changed case and an earlier one, and write a quick-start with a known answer.

**Week 16.** In Lamakū, hand in the saved source, your expected and observed test results, the quick-start, and your own explanation. Check the assignment for the presentation format. If a restricted portfolio is offered, use a non-identifying excerpt.

For your individual explanation, start with an unfamiliar input. Predict the result, run it, and point to the step that decided it. Then explain which feedback led you to change something and one question your tests leave open. You can practise with the sentence “I chose ___ because I observed ___.” If AI helped, include what it suggested, what you checked, and what you decided.

## 11.7 Recap and notebook practice

A tolerance sets an allowed distance from a target. A regression test checks earlier work after an edit. In week 1 you asked what “60” meant to another person. Now you can give someone a labeled result, evidence for trusting it, and a way to check it themselves.

Practise on paper or in your editor with 11.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Using 11.1, ask what units the tolerance must use and why equality matters.
- **Trace with a tutor.** Choose a net force just inside or outside the band in 11.2 and wait for my predicted decision.
- **Debug.** Use 11.3 to give me a one-line revision. Wait for my test and my choice to accept, request a repair or restore the earlier file.

[Previous · 10 Designing an engineering tool](10-designing-an-engineering-tool.md) · [Weekly contents](../README.md#table-of-contents)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
