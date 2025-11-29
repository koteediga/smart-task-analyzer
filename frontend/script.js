const inputBox = document.getElementById("tasks-input");
const results = document.getElementById("results");
const analyzeBtn = document.getElementById("analyze-btn");
const suggestBtn = document.getElementById("suggest-btn");
const strategy = document.getElementById("strategy");

function priorityClass(score) {
  if (score >= 120) return "priority-high";
  if (score >= 80) return "priority-medium";
  return "priority-low";
}

function renderTasks(tasks, showExplanation = false) {
  results.innerHTML = "";

  tasks.forEach(task => {
    const card = document.createElement("div");
    card.className = `task-card ${priorityClass(task.score)}`;

    card.innerHTML = `
      <h3>${task.title}</h3>
      <p>Score: <b>${task.score}</b></p>
      <p>Due: ${task.due_date}</p>
      <p>Importance: ${task.importance}</p>
      <p>Estimated Hours: ${task.estimated_hours}</p>
      <p>Dependencies: ${task.dependencies.length}</p>
      ${showExplanation ? `<p><b>${task.explanation}</b></p>` : ""}
    `;

    results.appendChild(card);
  });
}

async function callApi(endpoint, showExplanation = false) {
  try {
    const payload = JSON.parse(inputBox.value);
    payload.strategy = strategy.value;

    const res = await fetch(`http://127.0.0.1:8000/api/tasks/${endpoint}/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const data = await res.json();

    if (endpoint === "analyze") {
      renderTasks(data.tasks);
    } else {
      renderTasks(data.top_tasks, true);
    }

  } catch (err) {
    results.innerHTML = `<p style="color:red;">Invalid JSON or Server Error</p>`;
  }
}

analyzeBtn.addEventListener("click", () => callApi("analyze"));
suggestBtn.addEventListener("click", () => callApi("suggest", true));
