# 06 · Compile, troubleshoot, and document a Rover program

ECE 160 · Edition 0.6.1 · Suggested weeks 7–8 · 90–115 minutes

[Weekly contents](../README.md#table-of-contents) · [Self-check (6.5)](#65-practice-and-feedback) · [Try it on your own (6.6)](#66-individual-build-record-and-transfer)

**Before you start.** This is the Python lab. You already know its engineering question from the browser Rover. Can the cart take the next leg and still keep its reserve? The new part is how you build and run the program. Keep two windows open. In the **editor** you save the program. In the **terminal** you type a command, press Enter, and read the reply. Open the Python 3 (CPython) setup directions for your device in Lamakū.

**By the end.** You’ll be able to compile the saved Python instructions into a runnable bytecode file, use a compiler message to repair one error, and use a route test to find a different error. You’ll document the repair so someone can repeat it. This is the required compile-and-debug lab (O4). The route also practises algorithm design (O1). Chapter 7 returns to browser JavaScript.

## 6.1 Follow one route from paper to a program

A rover starts at 50% charge. It must keep 20% in reserve. Its next trip costs 30 percentage points. The dispatcher says, “Take a leg if it will leave **at least** the reserve. Stop at the first leg you cannot take.” Before using a computer, write down whether the rover moves, what its gauge will read, and which words decide a tie.

Two classmates hand over the same rover screen capture. One can also give you the source, Python version, build command, and route that produced it. Imagine taking the next shift at the equipment desk. Which handoff lets you check a change to the reserve rule yourself?

| In your editor or terminal | What you have afterward |
| --- | --- |
| **Edit and save** `rover.py`. | **Source**, the Python instructions you can read and change. |
| **Compile** the saved file with CPython. | **Bytecode** in `rover.pyc`, instructions for the Python interpreter. A syntax error can stop this step. |
| **Run** the compiled file with a route. | **Output**, the trips completed and charge remaining. Compare these with your paper prediction. |

CPython is the Python implementation used in this lab. It normally handles compilation for you when you run a script. Here you give a separate build command so you can see whether the source compiled, locate the file it produced, and then test that particular build. The same Python installation can read the bytecode it wrote. [Python glossary on bytecode](https://docs.python.org/3/glossary.html#term-bytecode)

## 6.2 Build a known working version

Create a practice folder. Save the [Rover starter](../labs/rover.py) there as `rover.py`, or copy the entire source block below into a plain-text file with that name. Both contain the same program. Open your course terminal. It keeps track of one folder at a time. Type `pwd` and press Enter to see which folder it is using. Type `ls` to list the files there. Both commands work in PowerShell and Bash.

If `rover.py` is elsewhere, type `cd` (change folder), a space, and the path to your practice folder in quotation marks. For example, if the terminal is in `ECE160` and the file is in a folder named `rover-lab` inside it, enter `cd "rover-lab"`. Type `ls` again. Seeing the exact name `rover.py` is your check that you are ready to build. Enter these commands in the terminal window. Keep the editor open for the Python source below.

For your first reading, find just `def plan_route`. This function makes the route decision you know. Read `for cost in costs:` as “for each cost on the route.” The colon and indented lines group the steps that go together. Point to the `break` that stops the trip and the two lines that update charge and count when the leg fits. You can run the supplied input reader and test runner before learning how to write one yourself.

~~~python
# Campus Rover · ECE 160 · MIT License (see ../LICENSE-CODE.txt)
import re
import sys


def plan_route(charge, reserve, costs):
    completed = 0
    for cost in costs:
        projected = charge - cost
        # A leg may end at the reserve. A rejected leg consumes no charge.
        if projected < reserve:
            break
        charge = projected
        completed += 1
    return completed, charge


def read_route(text):
    fields = text.split()
    if not 4 <= len(fields) <= 11:
        return None
    # Each space-separated field must be one whole number, with an optional sign.
    if any(re.fullmatch(r"[+-]?[0-9]+", field) is None for field in fields):
        return None
    try:
        charge, reserve, count, *costs = map(int, fields)
    except ValueError:
        return None
    if not 0 <= reserve <= charge <= 100 or count != len(costs):
        return None
    if any(cost < 1 or cost > 100 for cost in costs):
        return None
    return charge, reserve, costs


def main():
    route = read_route(sys.stdin.read())
    if route is None:
        print("Invalid route input", file=sys.stderr)
        return 1
    completed, charge = plan_route(*route)
    print(f"Legs completed {completed}")
    print(f"Final charge {charge}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
~~~

The supplied `read_route` handles the typing details for you. Read `50 20 1 30` as **starting charge, reserve, number of legs, then one cost per leg**. Use spaces between whole numbers. Start at 0–100%, set the reserve between zero and the start, and supply 1–8 costs of 1–100 percentage points each. If the reader rejects the input, `main` prints `Invalid route input`. For valid input, `main` calls the planner and prints its two answers. The braces inside `f"Final charge {charge}%"` put the final value into a label, much like inserting a value into a JavaScript template string.

Enter these three commands **one at a time** in the terminal. If your course setup uses `python3` or `py -3`, substitute that command for `python` in **every** build and run. The first command should report Python 3. Run the third line only after the second succeeds.

~~~sh
python --version
python -m compileall -b -f rover.py
echo "50 20 1 30" | python rover.pyc
~~~

The middle command asks Python’s `compileall` tool to build the program. The `-b` option puts `rover.pyc` beside `rover.py`. The `-f` option asks for a fresh build. Look for the compile message and any errors, then use `ls` to find the new file. In the last command, the vertical bar passes the text from `echo` into the compiled program. If you typed only `python rover.pyc` and the terminal is waiting, press Ctrl+C to return to the prompt. Then enter the whole line, starting with `echo`. [Python’s compileall command-line options](https://docs.python.org/3/library/compileall.html#command-line-use)

Expected output from the **run** follows.

~~~text
Legs completed 1
Final charge 20%
~~~

Trace the decision. Fifty minus 30 is 20, exactly the reserve. The rover can take one trip and the gauge shows 20%. If you see those two lines, you’ve completed a full build and run. This is a good place to pause. Save your command and output. When you come back, run the same route once before trying the deliberate error in 6.3.

## 6.3 Cause and repair a compiler error

Keep a working copy of the starter. In your practice file, remove the colon from `for cost in costs:` and save. Run `python -m compileall -b -f rover.py` again. **A compiler error is the result you are looking for in this step.** Stop at the build. Copy the error message and the source line it points to into your lab notes. On recent CPython versions the message ends with

~~~text
SyntaxError: expected ':'
~~~

A **diagnostic** is the compiler’s report about a problem. Read the filename and line number, then compare the displayed line with the loop above. Python expected the colon that begins the loop body. Restore it, save, and run the build command again. After a successful compile, repeat the run for `50 20 1 30` and record the actual result. Compiler wording and line numbers can vary by version and by where you saved your edits.

If the terminal says `Can't list 'rover.py'`, use `pwd` and `ls` to check the folder and filename. If it cannot find `python`, check the launcher in your Lamakū setup directions. If you’re still stuck on setup, you can ask in Course Questions or by private UH email. Share the command, the message, and which step you reached. You can omit your username and the private parts of the file path. While you wait, you can still trace the route on paper.

After a failed build, an older `rover.pyc` can remain in the folder. Save the repair and confirm a successful fresh build before trusting another run.

## 6.4 A successful build can still give a wrong answer

With the colon restored, change only `if projected < reserve:` to `if projected <= reserve:`. Predict the outcome for a leg that lands exactly on the reserve. Save the edit, compile again, and run the compiled file on `50 20 1 30`. The build succeeds. The faulty run produces:

~~~text
Legs completed 0
Final charge 50%
~~~

Both comparisons are valid Python. Only one matches the dispatcher’s rule. With `<=` the program sees that 20 equals 20 and takes the `break` before storing the charge. That is a **logic defect**. The boundary test supplies the evidence for the repair. Restore `<`, save, recompile, and rerun the equality test. Expect one leg and 20%. Then try a route where you must stop in the middle.

~~~sh
echo "40 20 3 5 30 1" | python rover.pyc
~~~

Expected output follows.

~~~text
Legs completed 1
Final charge 35%
~~~

Trace it aloud. After the five-point leg the gauge reads 35%. Spending another 30 points would leave 5%, below the 20% reserve. The rover stops with 35% still on its gauge. It never attempts the last one-point leg. In your source comment, explain why the assignment to `charge` comes **after** the stop test.

[![CPython compiles rover.py to rover.pyc. A missing loop colon stops the build. After a successful build, the equality test gives one leg at 20% with the correct rule and zero legs at 50% with the faulty rule.](../figures/06-build-and-test-failures.png)](../figures/06-build-and-test-failures.svg)

**Figure 6.1. Finding a failure in the build or the run.** Follow the path for a missing colon to the compiler message. Follow the successful build to the two reserve comparisons. Each branch uses the same input, so the first difference in output points back to the stop decision.

**Repeat your route tests.** A **test runner** sends inputs to the compiled program and compares the output with answers you worked out separately. Open the supplied `check_rover.py` beside `rover.py` in the chapter examples, or save the following code with that name. Start at the list called `cases`. Read a row as “route to send, completed legs I expect, final charge I expect.” Trace one row on paper. Those two expected numbers come from the dispatch rule.

~~~python
# Campus Rover regression checks · MIT License (see ../LICENSE-CODE.txt)
from pathlib import Path
import subprocess
import sys


def main():
    compiled = Path(__file__).with_name("rover.pyc")
    if not compiled.is_file():
        print("Build rover.pyc successfully before running these checks.")
        return 1

    # Route text, expected completed legs, expected charge in percent.
    cases = [
        ("50 20 3 5 4 1", 3, 40),
        ("30 20 1 10", 1, 20),
        ("40 20 3 5 30 1", 1, 35),
    ]
    passed = True
    for route, legs, charge in cases:
        expected = [f"Legs completed {legs}", f"Final charge {charge}%"]
        run = subprocess.run(
            [sys.executable, str(compiled)], input=route + "\n",
            text=True, capture_output=True,
        )
        observed = run.stdout.splitlines()
        if run.returncode == 0 and observed == expected:
            print("PASS", route)
        else:
            passed = False
            print("FAIL", route)
            print("  Expected", expected)
            print("  Observed", observed, "exit", run.returncode)
            if run.stderr:
                print(run.stderr.strip())
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
~~~

1. In one practice folder, keep `rover.py` and `check_rover.py` side by side. Save the working route rule and run `python -m compileall -b -f rover.py`. After that succeeds, run `python check_rover.py` using the same Python. Look for three lines starting with `PASS`.
2. In this practice folder, try the `<=` change from the start of 6.4, save, and rebuild. Run the checks again. The equality row should say `FAIL`. Read its **Expected** and **Observed** lines side by side. That difference tells you which decision to revisit.
3. Restore `<`, save, rebuild, and rerun the checks. Add one row for a route you chose, with the two numbers you predicted by hand. A `PASS` tells you about that particular route.

## 6.5 Practice and feedback

**Self-check.** With a successful fresh build from section 6.3, replace the route in the run command with `50 20 2 10`. Before running the compiled file, identify what the `2` promises and look for that many costs.

**Check your result.** The input promises two costs and supplies one. The compiled program prints `Invalid route input` as an error message and exits with status 1, a signal that it couldn’t finish that run. Use the same build with the complete route `50 20 1 30`. One leg finishes at 20%. You changed the data and the same build ran successfully. What does that tell you about where to look for the first problem?

## 6.6 Individual build record and transfer

**Week 7.** Submit your commented `rover.py` and a short build and test record privately in Lamakū. Use what you collected in 6.2–6.4. Record the Python version, build and run commands, syntax message and repair. For the wrong and repaired comparisons, put the input, your prediction, and the actual output beside one another. Include an earlier route you reran. Imagine your instructor starting with the source in an empty folder. Could they build it and see the results you describe?

**Independent practice for week 8.** A teammate proposes testing the *current* charge before each leg. In a fresh practice copy change `if projected < reserve:` to `if charge < reserve:`. Invent a route where those two questions give different answers. Predict both outputs on paper, compile the altered file, run it, and identify the first wrong decision. Repair the rule and add a comment in your own words. Recompile and record what happens with your new route and a previous test. For the individual checkpoint use the instructor’s fresh case and independent-work directions.

## 6.7 Recap and notebook practice

The **source** is the file you edit. **Compilation** translates it to bytecode for CPython. A **syntax diagnostic** tells you where the compiler could not read the program. A **boundary test** checks behavior where a decision changes. A **regression test** reruns an earlier case after a repair to check that it still passes.

Practise on paper or in your editor with 6.5. Predict, try it, use a hint if needed, then check and explain. For optional notebook practice, select this chapter as the only source. Ask the tutor to give one question, wait for your attempt, and offer a smaller step or a new challenge based on your answer. Label its advice **Suggestion**. Mark a claim **Verified** after checking the cited passage or running the code yourself. Practice is ungraded.

- **Recall or flashcard.** Use section 6.1 to ask which file I edit, which one the build produces, and which one I run. Start with one of those questions.
- **Trace with a tutor.** Use section 6.4 to change one cost. Wait for me to predict the first decision and the stored charge before showing feedback.
- **Debug.** Use 6.3–6.4 to give me one failing build or test. Wait for me to choose the next command and explain what its result would establish.

You can complete the lab with the chapter, an editor, a terminal, and the worked build and test inputs. If the assignment permits it, Gemini Canvas is optional for a hint or a draft. Keep your own prediction, saved source, and actual Python build and run results. The course submission and instructor feedback belong in Lamakū.

[Previous · 05 Loops and stop rules](05-loops-and-stop-rules.md) · [Weekly contents](../README.md#table-of-contents) · [Next · 07 Functions and known answers](07-functions-and-known-answers.md)

Edition 0.6.1. Credit this chapter by title and edition. Original text and figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original source code uses the [MIT License](https://opensource.org/license/mit). Include the [2026 software notice](../LICENSE-CODE.txt) when redistributing code.
