from flask import Flask, request, redirect, render_template_string
import os

app = Flask(__name__)
FILE = "todos.txt"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Todo App</title>
</head>
<body>
    <h1>Todo Application</h1>

    <form method="POST" action="/add">
        <input type="text" name="task" placeholder="Enter task" required>
        <button type="submit">Add Task</button>
    </form>

    <h2>Your Tasks</h2>
    <ul>
    {% for i, task in tasks %}
        <li>{{ i+1 }}. {{ task }} <a href="/delete/{{ i }}">❌</a></li>
    {% endfor %}
    </ul>
</body>
</html>
"""

def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return f.read().splitlines()

def save_tasks(tasks):
    with open(FILE, "w") as f:
        for t in tasks:
            f.write(t + "\n")

from flask import Flask, request, redirect, render_template_string
import os

app = Flask(__name__)
FILE = "todos.txt"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Todo App</title>
</head>
<body>
    <h1>Todo Application</h1>

    <form method="POST" action="/add">
        <input type="text" name="task" placeholder="Enter task" required>
        <button type="submit">Add Task</button>
    </form>

    <h2>Your Tasks</h2>
    <ul>
    {% for i, task in tasks %}
        <li>{{ i+1 }}. {{ task }} <a href="/delete/{{ i }}">❌</a></li>
    {% endfor %}
    </ul>
</body>
</html>
"""

def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return f.read().splitlines()

def save_tasks(tasks):
    with open(FILE, "w") as f:
        for t in tasks:
            f.write(t + "\n")

@app.route("/")
def index():
    tasks = load_tasks()
    return render_template_string(HTML, tasks=list(enumerate(tasks)))

@app.route("/add", methods=["POST"])
def add():
    task = request.form["task"]
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    return redirect("/")

@app.route("/delete/<int:i>")
def delete(i):
    tasks = load_tasks()
    if i < len(tasks):
        tasks.pop(i)
        save_tasks(tasks)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
@app.route("/")
def index():
    tasks = load_tasks()
    return render_template_string(HTML, tasks=list(enumerate(tasks)))

@app.route("/add", methods=["POST"])
def add():
    task = request.form["task"]
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    return redirect("/")

@app.route("/delete/<int:i>")
def delete(i):
    tasks = load_tasks()
    if i < len(tasks):
        tasks.pop(i)
        save_tasks(tasks)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
