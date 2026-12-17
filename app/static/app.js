async function createTask(event) {
  event.preventDefault();
  const form = event.currentTarget;
  const errorEl = document.getElementById("create-error");
  errorEl.hidden = true;
  errorEl.textContent = "";

  const payload = {
    title: form.title.value,
    description: form.description.value,
    assignee: form.assignee.value,
    priority: form.priority.value,
    status: form.status.value,
  };

  const response = await fetch("/api/tasks", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    let message = "Could not create task.";
    try {
      const body = await response.json();
      if (body.detail) {
        message = typeof body.detail === "string" ? body.detail : JSON.stringify(body.detail);
      }
    } catch (_) {
      // keep default message
    }
    errorEl.textContent = message;
    errorEl.hidden = false;
    return;
  }

  window.location.reload();
}

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("create-form");
  if (form) {
    form.addEventListener("submit", createTask);
  }

  // T026 intentionally not implemented: edit form submit wiring.
});
