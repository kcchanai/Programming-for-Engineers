# 10 · Designing and building a small engineering tool

ECE 160 · Edition 0.6.1 · Suggested weeks 13–14 · 55–75 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (10.5)](#105-practice-and-feedback) · [Try it on your own (10.6)](#106-capstone-proposal-and-first-build)

**Before you start.** This chapter begins your **capstone**, the final project where you bring together things you’ve already tried. You’ll start with one person and one question. The class example uses a cart. You can also build from a familiar problem such as checking a route or working with measurements.

**By the end.** You’ll be able to turn someone’s request into a small tool that runs, then show the person a test that answers their question. This draws on O1 (design an algorithm), O2 (translate the mathematics), and O3 (write, test, and debug).

## 10.1 From “make a statics app” to a testable question

Someone at the lab table asks for a “statics app.” **Statics** studies forces in balance on objects at rest. That request could lead to a big project, so ask which decision the person needs to make. “Three people pull on a cart along one straight track. Do the pulls cancel?” is small enough to answer here. A **force** is a push or pull measured in newtons (N). Choose right as positive and left as negative. Add the pulls with their signs to get the **net force** along the track.

Choose who would use a small tool during a campus event. A cart team might need to check signed pulls. A checkout helper might need to tell a borrower whether a set of trips fits a battery reserve. Write the one decision that person has to make. It will give you a way to decide which feature to build first.

[![Three arrows share a horizontal reference. An 8 N pull points right, and 3 N and 5 N pulls point left. Their lengths represent their magnitudes.](../figures/10-signed-forces-on-a-cart.png)](../figures/10-signed-forces-on-a-cart.svg)

**Figure 10.1. Three pulls on a cart.** Each arrow represents a pull along the same horizontal axis. Choose right as positive and write the signed inputs before adding. If the 5 N leftward pull becomes 4 N, which way will the net force point? Check both cases in section 10.2.

Read the arrows as `+8, -3, -5` newtons. After the first two pulls, 5 N remains to the right. The last leftward pull brings the total to 0 N. What would someone watching the cart see? Assume these are all the horizontal forces and the track is in a stationary lab. A cart at rest can stay at rest. A cart already rolling steadily can keep rolling. As long as those forces keep cancelling, the cart’s horizontal velocity stays the same. To judge whether those pulls might turn the cart, we’d also need to know where they act. [OpenStax, Newton’s second law](https://openstax.org/books/university-physics-volume-1/pages/5-3-newtons-second-law)

Ask the partner what they would need to see on screen to trust the tool. “When I enter the three pulls, show their signed total in newtons and tell me whether they balance.” That is a **requirement**. An **acceptance test** makes the request concrete. Give the program `8,-3,-5` and check for a net of 0 N and the word `Balanced`. Someone who has never seen the code can perform that test.

## 10.2 Write the brief and choose the smallest build

This version accepts whole numbers of newtons, separated by commas. The sign records which way each force points. Type a rightward pull as `8` or `+8` and a leftward pull as `-3`. An empty entry leaves a force unknown. A fraction such as `2.5` is outside this first version’s input rules. Predict the result for each row before reading its expected observation.

| Input in N | Expected observation | Reason for choosing it |
| --- | --- | --- |
| `8,-3,-5` | 0 N, balanced | Contains opposing directions |
| `8,-3,-4` | +1 N, unbalanced | A one-unit difference changes the decision |
| `8,,-5` | A missing-value message | The program should report the missing field and withhold a net result |

For a first version, follow one input all the way to one useful answer. Here that means taking a list of pulls, adding them with their signs, and telling the person at the track what the net force is. A plain text result gives you something to test before you spend time on the screen design.

**Write the design brief before requesting a build.** Your lab partner says, “Tell me when these pulls are close enough.” If you work alone, use that sentence as the interview. What decision will the person make from the screen? What does “close enough” mean for this instrument? What would they expect exactly at the limit? Two reasonable drafts could label any nonzero net as unbalanced or allow the instrument’s stated tolerance. Choose an input where they would disagree. Write its expected label and the assumption behind it before you look at either implementation.

The first build in this chapter uses exact balance with whole newtons. A possible tolerance revision is reserved for the handoff. For your own project, name the one behavior you want first, the input and units it needs, and the output you can check. If you delegate the screen, keep the mathematical rule and test expectations in your own notes. Ask for clarification if a suggested change would alter the accepted inputs or the engineering decision.

## 10.3 Run an end-to-end version

Save this block as `force-check.html` and open it in a browser. Activate **Check forces** with the default entry. Edit the field to run the other two cases.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>One-axis force check</title>
<style>pre { white-space: pre-wrap; overflow-wrap: anywhere; }</style>
<main>
<h1>One-axis force check</h1>
<label for="forces">Signed whole-number forces in N, separated by commas
</label>
<input id="forces" value="8,-3,-5">
<button id="check" type="button">Check forces</button>
<pre id="answer" role="status">Ready.</pre>
</main>
<script>
function checkForces(text) {
  const parts = text.split(",");
  let net = 0;
  for (const part of parts) {
    const token = part.trim();
    if (token === "") return "Enter a value for each force.";
    if (!/^[+-]?\d+$/.test(token)) return "Use whole-number forces in N.";
    const force = Number(token);
    if (!Number.isSafeInteger(force)) return "Force exceeds the safe integer range.";
    net += force;
    if (!Number.isSafeInteger(net)) {
      return "Total exceeds the exact integer range.";
    }
  }
  let decision = "Unbalanced";
  if (net === 0) decision = "Balanced";
  return "Net " + net + " N\n" + decision;
}
document.getElementById("check").onclick = function () {
  const text = document.getElementById("forces").value;
  document.getElementById("answer").textContent = checkForces(text);
};
</script>
</html>
~~~

Expected result for the default case:

~~~text
Net 0 N
Balanced
~~~

With `8,-3,-4` the expected result is:

~~~text
Net 1 N
Unbalanced
~~~

The running total has a name, an **accumulator**. `net += force` means `net = net + force`. Cover the rightmost column and work one line at a time.

| Force read | `net` before | `net` after |
| --- | --- | --- |
| +8 N | 0 N | +8 N |
| −3 N | +8 N | +5 N |
| −5 N | +5 N | 0 N |

The Rover’s counter added one for every completed leg. This accumulator adds the actual signed pull on each pass. The decision at the bottom uses the final total.

On a first reading, follow one signed number into `net += force`. When you want to inspect the input checks, try `-3`, then `2.5`. The first has a sign and whole digits. The second contains a decimal point, which this version reports. Checking the written text first also handles very long decimals. For example, `2.0000000000000001` can round to 2 during conversion. `Number.isSafeInteger` checks that JavaScript can distinguish each whole input and each running total from its neighbors.

## 10.4 Ask which tests would reveal lost direction

In a practice copy, change `net += force;` to `net += Math.abs(force);`. The absolute value gives the magnitude of each force. Predict what happens for `2,3` and for the balanced default case before running either.

The first gives a net of 5 N with either implementation. For the default, the changed calculation gives 8 + 3 + 5 = 16 N and reports unbalanced. The failing mixed-direction case locates the first wrong step at the first leftward force. Restore the signed addition and rerun both cases. Explain why a set of tests containing only positive forces would miss this defect.

## 10.5 Practice and feedback

**Self-check.** Try the force entry `4,-9` in section 10.3. Before running it, sketch an arrow for each force. Predict the net force, its direction, and the message a teammate should see.

**Check your result.** The report reads `Net -5 N` and `Unbalanced`. Four newtons to the right cancel four of the nine newtons to the left. The remaining five point left. Explain why checking the word *Unbalanced* alone would miss a program that dropped the sign.

## 10.6 Capstone proposal and first build

Start your own project by picturing one person who needs an answer. A circuits partner might ask, “Which resistor gives me the target voltage?” A lab partner with cart readings might ask, “What was its average velocity?” Pick one question you can check on paper. A useful first sentence is “Given [input and unit], my tool tells [person] the [result] they need to make [decision].” State what you assume, work one answer by hand, and choose one boundary or invalid input. Use synthetic or approved practice data.

**Week 13.** Write the person’s question and one test they could check by hand. If choosing a topic has you stuck, start with a person from an earlier chapter and change one decision they need to make.

**Week 14.** Submit a runnable first version and its tests in Lamakū Assignments. Ask for feedback on something you can point to. For example, “The display says `-1 N`. Would a first-time reader know which way the pull points?” Give your input, prediction, and actual result. For your individual demonstration, explain one requirement and change an input to show how your algorithm handles it. If AI drafted code, describe the decision you made after checking its output.

## 10.7 Recap and notebook practice

A specification connects a user need to observable behavior. An acceptance test contains an independently justified result. A signed sum keeps direction and an accumulator preserves the partial total while the program visits the inputs.

Practise on paper or in your editor with 10.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Use 10.1 to ask what makes a requirement testable for this cart.
- **Trace with a tutor.** From 10.3, give me three signed forces and ask for the accumulator after just the first two.
- **Debug.** Use 10.2 and 10.4 to give me one ambiguous request. Wait for my clarifying question and distinguishing input before proposing code.

[Previous · 09 Investigating motion data](09-investigating-motion-data.md) · [Weekly contents](../README.md#table-of-contents) · [Next · 11 Revision and handoff](11-revision-and-handoff.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
