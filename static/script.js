
// API address
const API_URL = "/api/tasks";

// HTML elements
const taskList = document.getElementById("task-list");
const taskForm = document.getElementById("task-form");

const addTaskButton = document.getElementById("add-task-button");
const cancelButton = document.getElementById("cancel-button");

const titleInput = document.getElementById("task-title");
const descriptionInput = document.getElementById("task-description");
const priorityInput = document.getElementById("task-priority");
const searchInput = document.getElementById("task-search");

let currentFilter = "all";
let searchDebounceTimer;
let activeTasksRequest;


// -------------------------
// GET TASKS
// -------------------------

async function loadTasks() {

    // Cancel an outdated search request when the user keeps typing.
    activeTasksRequest?.abort();
    activeTasksRequest = new AbortController();
    const requestController = activeTasksRequest;
    const query = new URLSearchParams();
    const searchTerm = searchInput.value.trim();
    if (searchTerm) {
        query.set("search", searchTerm);
    }
    const requestUrl = query.size ? `${API_URL}?${query}` : API_URL;

    taskList.innerHTML = '<p class="loading-message">Loading tasks...</p>';

    try {

        const response = await fetch(requestUrl, { signal: requestController.signal });

        if (!response.ok) {
            throw new Error("Could not retrieve tasks");
        }

        const tasks = await response.json();

        displayTasks(tasks);

        updateStatistics(tasks);

    } catch (error) {

        if (error.name === "AbortError") {
            return;
        }

        // An older request may finish after a newer one has started.
        if (requestController !== activeTasksRequest) {
            return;
        }

        taskList.innerHTML =
            '<p class="empty-message">Unable to load tasks. Please try again.</p>';

        console.error(error);

    }
}

searchInput.addEventListener("input", function () {
    clearTimeout(searchDebounceTimer);
    searchDebounceTimer = setTimeout(loadTasks, 250);
});


// -------------------------
// DISPLAY TASKS
// -------------------------

function displayTasks(tasks) {

    taskList.innerHTML = "";

    let filteredTasks = tasks;

    if (currentFilter === "pending") {
        filteredTasks = tasks.filter(task => !task.completed);
    }

    if (currentFilter === "completed") {
        filteredTasks = tasks.filter(task => task.completed);
    }

    if (filteredTasks.length === 0) {

        taskList.innerHTML =
            '<p class="empty-message">No tasks found. Add a new task!</p>';

        return;
    }

    filteredTasks.forEach(task => {

        const taskCard = document.createElement("div");

        taskCard.className = task.completed
            ? "task-card completed"
            : "task-card";

        const taskDetails = document.createElement("div");
        taskDetails.className = "task-details";

        const taskTitle = document.createElement("h3");
        taskTitle.textContent = task.title;

        const taskDescription = document.createElement("p");
        taskDescription.textContent = task.description || "No description provided";

        const priority = document.createElement("span");
        priority.className = `priority priority-${task.priority.toLowerCase()}`;
        priority.textContent = `${task.priority} priority`;

        taskDetails.appendChild(taskTitle);
        taskDetails.appendChild(taskDescription);
        taskDetails.appendChild(priority);

        const checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.className = "task-checkbox";
        checkbox.checked = task.completed;

        checkbox.addEventListener("change", function () {
            toggleTask(task.id, checkbox.checked);
        });

        const status = document.createElement("span");

        status.className = task.completed
            ? "status done"
            : "status";

        status.textContent = task.completed
            ? "Completed"
            : "Pending";

        const deleteButton = document.createElement("button");

        deleteButton.className = "delete-button";
        deleteButton.textContent = "×";
        deleteButton.title = "Delete task";

        deleteButton.addEventListener("click", function () {
            deleteTask(task.id);
        });

        taskCard.appendChild(checkbox);
        taskCard.appendChild(taskDetails);
        taskCard.appendChild(status);
        taskCard.appendChild(deleteButton);

        taskList.appendChild(taskCard);

    });

}


// -------------------------
// UPDATE STATISTICS
// -------------------------

function updateStatistics(tasks) {

    const total = tasks.length;

    const completed = tasks.filter(task => task.completed).length;

    const pending = total - completed;

    document.getElementById("total-count").textContent = total;

    document.getElementById("completed-count").textContent = completed;

    document.getElementById("pending-count").textContent = pending;

}


// -------------------------
// CREATE TASK
// -------------------------

async function createTask(event) {

    event.preventDefault();

    const taskData = {
        title: titleInput.value.trim(),
        description: descriptionInput.value.trim(),
        priority: priorityInput.value
    };

    if (!taskData.title) {
        alert("Please enter a task title.");
        return;
    }

    try {

        const response = await fetch(API_URL, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(taskData)

        });

        if (!response.ok) {
            const errorBody = await response.json().catch(() => null);
            const details = errorBody?.detail;
            const message = Array.isArray(details)
                ? details.map(item => `${item.loc?.slice(1).join(".") || "field"}: ${item.msg}`).join("\n")
                : details || "Could not create task";
            throw new Error(message);
        }

        taskForm.reset();

        taskForm.classList.add("hidden");

        currentFilter = "all";

        updateActiveFilter();

        await loadTasks();

    } catch (error) {

        alert(`Could not create task: ${error.message}`);

        console.error(error);

    }

}


// -------------------------
// UPDATE TASK STATUS
// -------------------------

async function toggleTask(taskId, completed) {

    try {

        const response = await fetch(`${API_URL}/${taskId}`, {

            method: "PUT",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                completed: completed
            })

        });

        if (!response.ok) {
            throw new Error("Could not update task");
        }

        await loadTasks();

    } catch (error) {

        alert("Unable to update task.");

        console.error(error);

        await loadTasks();

    }

}


// -------------------------
// DELETE TASK
// -------------------------

async function deleteTask(taskId) {

    const confirmed = confirm("Are you sure you want to delete this task?");

    if (!confirmed) {
        return;
    }

    try {

        const response = await fetch(`${API_URL}/${taskId}`, {
            method: "DELETE"
        });

        if (!response.ok) {
            throw new Error("Could not delete task");
        }

        await loadTasks();

    } catch (error) {

        alert("Unable to delete task.");

        console.error(error);

    }

}


// -------------------------
// FILTER TASKS
// -------------------------

function updateActiveFilter() {

    document.querySelectorAll(".filter-button").forEach(button => {

        button.classList.toggle(
            "active",
            button.dataset.filter === currentFilter
        );

    });

}

document.querySelectorAll(".filter-button").forEach(button => {

    button.addEventListener("click", async function () {

        currentFilter = button.dataset.filter;

        updateActiveFilter();

        await loadTasks();

    });

});


// -------------------------
// FORM EVENTS
// -------------------------

addTaskButton.addEventListener("click", function () {

    taskForm.classList.remove("hidden");

    titleInput.focus();

});

cancelButton.addEventListener("click", function () {

    taskForm.reset();

    taskForm.classList.add("hidden");

});

taskForm.addEventListener("submit", createTask);


// -------------------------
// START APPLICATION
// -------------------------

loadTasks();
