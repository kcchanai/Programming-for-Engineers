# Gemini Notebook setup and study guide

ECE 160 · Edition 0.6.1 · Use one chapter at a time

Read the chapter first and try one example. If you want another way to practise, use its notebook. The chapter’s paper-and-editor route covers the same skills. Generated questions, flashcards, quizzes, and scores are ungraded.

## Open one chapter and choose your practice

Download the assigned chapter PDF from the [weekly contents](README.md#table-of-contents). The course format is one PDF per Gemini Notebook. Use the matching chapter notebook link from Lamakū when it is available. In Studio, choose an available **Easy**, **Medium**, or **Hard** quiz. Easy checks one idea, Medium practices the kind of reasoning used in the labs and individual checkpoints, and Hard is an optional transfer or debugging challenge. The labels describe the questions. Choose the kind of practice you want today and move between levels as you learn. If your preferred level is unavailable, use the chapter’s self-check or ask notebook chat for one question at that level. All quizzes are ungraded.

If a quiz stays on its loading screen, choose **Open in new tab** in the quiz viewer. On the instructor account, the separate player showed the question, hint, answer feedback, and Next control. Each chapter also supports the practice loop without a notebook.

For offline practice, open the PDF’s self-check in the fifth numbered section. Cover the worked result, predict what will happen, and test your reasoning on paper or with the example program. The numbered sections also let you look up the basis for a Studio answer.

## Practice one decision at a time

**Predict → try → hint if needed → verify → explain.** Write a prediction before running anything. Try it in the editor, on paper, or in the terminal. If you are stuck, ask for one hint and try the step again. Open any cited passage, check the assumptions and units, or run the exact input yourself. Finish with a sentence explaining why the result followed. A confident answer or an attached citation can still be wrong.

Paste this once, then add a prompt from the end of your chapter:

> Use only the selected chapter and name its numbered section. Ask one question at a time and wait for my attempt. Ask before revealing a solution. If I miss a step, give one hint and let me retry on a simpler case. If I explain it accurately, change one input or constraint. Label unconfirmed ideas **Suggestion**. Use **Verified** only for a claim I have checked against the actual passage or a run I performed. If the chapter lacks the information, say so. Ask me to explain the result before moving on.

You can ask for a smaller step in your own words. For the Rover lesson, try “I can find `charge`, but I lose track on the second leg. Give me one leg cost. Wait while I tell you what the gauge says before and after.” On paper, cover the next row of the trace and ask yourself exactly the same question.

Suppose a tutor says the midpoint voltage must be 6 V in chapter 03’s unequal case. Predict the lower resistor’s share of the total. Open 3.2 to check which resistor lies below the midpoint. Run 3.4 with 9 V, 2 kΩ above, and 1000 Ω below. The midpoint is 3 V. A 6 V answer describes the other voltage drop. Keep the reason for the correction in your own words. [Google’s guide to source citations](https://support.google.com/gemininotebook/answer/16179559?hl=en)

For a design conversation, try “Act as my lab partner. Give me a short request with one unresolved detail. Wait for me to ask a clarifying question. Then let me choose the rule and predict an input that could show it is wrong.” For a code review, supply only a fictional case and the short change. Ask the tutor to wait for your acceptance decision and to cite the chapter section it used. You can use the two proposed behaviors in the chapter as the two sides of the conversation on paper.

## Adjust a quiz or flashcards

In a notebook you can edit, use the flashcard or quiz option in Studio if it is available. Choose a small set, a section, a topic, and a difficulty. For an early attempt, request one value to trace. Next, request a boundary or a change of units. For a harder attempt, request a defect and design a test that distinguishes it. Use chat when you want the next question to depend on your answer. Answer cards before revealing the back. Check a disputed item against a cited passage or an actual run and correct or discard it. [Google's flashcard and quiz guide](https://support.google.com/gemininotebook/answer/16958963?hl=en)

When the instructor posts a new edition, replace the earlier PDF with the revised chapter PDF, select that source for chat, and check the edition printed under the chapter title. Regenerate any cards or quizzes you want to use with the revision. Old generated cards can still reflect the earlier file. [Google's source guide](https://support.google.com/gemininotebook/answer/16215270?hl=en)

For the Python Rover, import chapter 06 and ask for one hint tied to section 6.3 or 6.4. Keep your first prediction. Verify a syntax claim by compiling, or a route claim by running the freshly built `rover.pyc`. Record your own output. If you use Gemini Canvas for optional drafting when allowed, save the source and do the same build and tests in the course Python environment.

## Study without AI

Open the same chapter and cover its worked result. Predict one output, try it on paper or in the program, and use the printed hint if needed. Compare your result with the example. If they differ, start with the first value that changed and explain what happened there. For another try, change one input. Then move to the chapter’s independent task.

If you need another explanation, name the chapter and section and share the input, your prediction, and what appeared. If you’re stuck before the first run, naming the step where you lost your place is enough. Use Lamakū Course Questions or private UH email for help. Lamakū Assignments holds the work your instructor asks you to submit.

[Return to the book](README.md)
