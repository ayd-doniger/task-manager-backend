from flask import Flask, jsonify, request
from flask_cors import CORS
from uuid import uuid4

app = Flask(__name__)
CORS(app)

tasks = [
    {"id": "1", "title": "Learn Kubernetes Deployments", "completed": False},
    {"id": "2", "title": "Deploy an app with Argo CD", "completed": True},
]

@app.get("/health")
def health():
    return jsonify(status="ok"), 200

@app.get("/api/tasks")
def get_tasks():
    return jsonify(tasks)

@app.post("/api/tasks")
def add_task():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    if not title:
        return jsonify(error="title is required"), 400
    task = {"id": str(uuid4()), "title": title, "completed": False}
    tasks.append(task)
    return jsonify(task), 201

@app.patch("/api/tasks/<task_id>")
def update_task(task_id):
    task = next((item for item in tasks if item["id"] == task_id), None)
    if task is None:
        return jsonify(error="task not found"), 404
    data = request.get_json(silent=True) or {}
    if "completed" in data:
        task["completed"] = bool(data["completed"])
    return jsonify(task)

@app.delete("/api/tasks/<task_id>")
def delete_task(task_id):
    global tasks
    before = len(tasks)
    tasks = [item for item in tasks if item["id"] != task_id]
    if len(tasks) == before:
        return jsonify(error="task not found"), 404
    return "", 204

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
