for (const code of document.querySelectorAll("main pre > code")) {
  const pre = code.parentElement;
  const language = pre.closest(".highlighter-rouge")?.className.match(/\blanguage-(\S+)/)?.[1];
  const bar = document.createElement("div");
  bar.className = "code-toolbar";
  const label = document.createElement("span");
  label.textContent = language === "sh" ? "Shell" : language || "Text";

  const button = document.createElement("button");
  button.type = "button";
  button.textContent = "Copy";
  button.setAttribute("aria-live", "polite");
  let reset;
  button.addEventListener("click", async () => {
    clearTimeout(reset);
    try {
      // Drop the final newline so pasting a shell command doesn't run it.
      await navigator.clipboard.writeText(code.textContent.replace(/\n$/, ""));
      button.textContent = "Copied";
    } catch {
      window.getSelection().selectAllChildren(code);
      button.textContent = "Selected · copy manually";
    }
    reset = setTimeout(() => { button.textContent = "Copy"; }, 2500);
  });

  bar.append(label, button);
  pre.before(bar);
}
