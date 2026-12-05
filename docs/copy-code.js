for (const code of document.querySelectorAll("pre > code")) {
    const toolbar = document.createElement("div");
    toolbar.className = "d-flex flex-wrap align-items-center justify-content-end gap-2 p-2";

    const status = document.createElement("span");
    status.setAttribute("role", "status");

    const button = document.createElement("button");
    button.type = "button";
    button.className = "btn btn-outline-secondary py-2";
    button.textContent = "Copy code";
    button.addEventListener("click", async () => {
        try {
            await navigator.clipboard.writeText(code.textContent);
            status.textContent = "Copied";
        } catch {
            status.textContent = "Clipboard unavailable. Select the code to copy it.";
        }
    });

    toolbar.append(status, button);
    code.parentElement.before(toolbar);
}
