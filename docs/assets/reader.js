"use strict";

function predictionFeedback(field, answer) {
  const value = field.value.trim();
  if (!value) return "Make a prediction here first. You can open the hint for a starting point.";
  if (typeof answer === "string") return value === answer ? "" : field.dataset.retry;

  const number = value.replace("−", "-").replace(",", ".");
  if (!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(number)) {
    return "Enter just the number in the units shown. Use a minus sign for a negative value.";
  }
  if (Number(number) === answer) return "";
  if (Number(number) === -answer && field.hasAttribute("data-signed")) {
    return "The magnitude matches. Check which direction is positive, then try the sign again.";
  }
  return field.dataset.retry;
}

function enablePractice(practice) {
  const picker = practice.querySelector(".case-picker");
  const prompts = practice.querySelectorAll(".practice-question");
  const solutions = practice.querySelectorAll("[data-answers]");
  const form = practice.querySelector("form");
  const fields = form.querySelectorAll("[data-retry]");
  const feedback = form.querySelector(".feedback");
  const retry = form.querySelector(".retry");
  const hint = practice.querySelector(".hint");
  const solution = practice.querySelector(".solution");

  function clearFeedback() {
    for (const field of fields) {
      field.removeAttribute("aria-invalid");
      field.removeAttribute("aria-describedby");
    }
    feedback.textContent = "";
    retry.hidden = true;
    solution.open = false;
  }

  function changeCase() {
    prompts.forEach((prompt, i) => {
      prompt.hidden = i !== picker.selectedIndex;
      solutions[i].hidden = prompt.hidden;
    });
    form.reset();
    clearFeedback();
    hint.open = false;
  }

  picker.addEventListener("change", changeCase);
  form.addEventListener("input", clearFeedback);
  retry.addEventListener("click", () => {
    const field = form.querySelector('[aria-invalid="true"]');
    if (field) field.value = "";
    else form.reset();
    clearFeedback();
    (field || fields[0]).focus();
  });
  form.addEventListener("submit", event => {
    event.preventDefault();
    clearFeedback();
    const answers = JSON.parse(solutions[picker.selectedIndex].dataset.answers);
    retry.hidden = false;
    for (const [i, field] of fields.entries()) {
      const message = predictionFeedback(field, answers[i]);
      if (message) {
        field.setAttribute("aria-invalid", "true");
        field.setAttribute("aria-describedby", feedback.id);
        feedback.textContent = "Revisit “" + field.labels[0].textContent + ".” " + message;
        if (field.value.trim()) hint.open = true;
        return;
      }
    }
    feedback.textContent = "Correct. Compare your reasoning with the steps below, then change the input and predict again.";
    hint.open = false;
    solution.open = true;
  });
  changeCase();
  picker.parentElement.hidden = false;
  form.hidden = false;
}

for (const practice of document.querySelectorAll(".practice")) enablePractice(practice);

for (const block of document.querySelectorAll(".prose pre")) {
  const code = block.querySelector("code");
  if (!code) continue;

  const box = document.createElement("div");
  box.className = "code-box";
  const bar = document.createElement("div");
  bar.className = "code-bar";
  const status = document.createElement("span");
  status.className = "copy-status";
  status.setAttribute("role", "status");
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = "Copy";
  button.setAttribute("aria-label", "Copy this block");
  bar.append(status, button);
  block.before(box);
  box.append(bar, block);

  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = "Copied.";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = "Selected. Use your device’s Copy command.";
    }
  });
}
