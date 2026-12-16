
from flask import Blueprint, request, jsonify, g
from app.database import get_db_connection
from app.auth import token_required

task_bp = Blueprint("tasks", __name__, url_prefix="/tasks")


@task_bp.route("", methods=["POST"])
@token_required
def create_task():

    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    title = data.get("title", "").strip()
    description = data.get("description", "")
    status = data.get("status", "pending")
    priority = data.get("priority", "medium")

    if not title:
        return jsonify({"error": "Title is required"}), 400

    if status not in ["pending", "in_progress", "done"]:
        return jsonify({"error": "Invalid status"}), 400

    if priority not in ["low", "medium", "high"]:
        return jsonify({"error": "Invalid priority"}), 400

    connection = get_db_connection()

    try:
        cursor = connection.execute(
            """INSERT INTO tasks
            (user_id, title, description, status, priority)
            VALUES (?, ?, ?, ?, ?)""",
            (g.user_id, title, description, status, priority)
        )

        connection.commit()
        task_id = cursor.lastrowid

        return jsonify({
            "message": "Task created successfully",
            "task_id": task_id
        }), 201

    finally:
        connection.close()


@task_bp.route("", methods=["GET"])
@token_required
def get_tasks():

    status = request.args.get("status")
    priority = request.args.get("priority")

    page = request.args.get("page", 1, type=int)
    limit = request.args.get("limit", 10, type=int)

    if page < 1 or limit < 1 or limit > 100:
        return jsonify({"error": "Invalid pagination values"}), 400

    if status and status not in ["pending", "in_progress", "done"]:
        return jsonify({"error": "Invalid status"}), 400

    if priority and priority not in ["low", "medium", "high"]:
        return jsonify({"error": "Invalid priority"}), 400

    query = "SELECT * FROM tasks WHERE user_id = ?"
    values = [g.user_id]

    if status:
        query += " AND status = ?"
        values.append(status)

    if priority:
        query += " AND priority = ?"
        values.append(priority)

    query += " ORDER BY id DESC LIMIT ? OFFSET ?"
    values.extend([limit, (page - 1) * limit])

    connection = get_db_connection()

    try:
        tasks = connection.execute(query, values).fetchall()
        task_list = [dict(task) for task in tasks]

        count_query = "SELECT COUNT(*) FROM tasks WHERE user_id = ?"
        count_values = [g.user_id]

        if status:
            count_query += " AND status = ?"
            count_values.append(status)

        if priority:
            count_query += " AND priority = ?"
            count_values.append(priority)

        total = connection.execute(
            count_query, count_values
        ).fetchone()[0]

        return jsonify({
            "tasks": task_list,
            "page": page,
            "limit": limit,
            "total": total
        }), 200

    finally:
        connection.close()

@task_bp.route("/<int:task_id>", methods=["GET"])
@token_required
def get_task(task_id):

    connection = get_db_connection()

    try:
        task = connection.execute(
            "SELECT * FROM tasks WHERE id = ? AND user_id = ?",
            (task_id, g.user_id)
        ).fetchone()

        if task is None:
            return jsonify({"error": "Task not found"}), 404

        return jsonify({"task": dict(task)}), 200

    finally:
        connection.close()
@task_bp.route("/<int:task_id>", methods=["PATCH"])
@token_required
def update_task(task_id):
    data = request.get_json()

    conn = get_db_connection()

    task = conn.execute(
        "SELECT * FROM tasks WHERE id = ? AND user_id = ?",
        (task_id, g.user_id)
    ).fetchone()

    if task is None:
        conn.close()
        return jsonify({"error": "Task not found"}), 404

    title = data.get("title", task["title"])
    description = data.get("description", task["description"])
    status = data.get("status", task["status"])
    priority = data.get("priority", task["priority"])

    if status not in ["pending", "in_progress", "done"]:
        conn.close()
        return jsonify({"error": "Invalid status"}), 400

    if priority not in ["low", "medium", "high"]:
        conn.close()
        return jsonify({"error": "Invalid priority"}), 400

    conn.execute(
        """
        UPDATE tasks
        SET title = ?, description = ?, status = ?, priority = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = ? AND user_id = ?
        """,
        (title, description, status, priority, task_id, g.user_id)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Task updated successfully"}), 200

@task_bp.route("/<int:task_id>", methods=["DELETE"])
@token_required
def delete_task(task_id):

    connection = get_db_connection()

    try:
        task = connection.execute(
            "SELECT * FROM tasks WHERE id = ? AND user_id = ?",
            (task_id, g.user_id)
        ).fetchone()

        if task is None:
            return jsonify({"error": "Task not found"}), 404

        connection.execute(
            "DELETE FROM tasks WHERE id = ? AND user_id = ?",
            (task_id, g.user_id)
        )

        connection.commit()

        return jsonify({
            "message": "Task deleted successfully"
        }), 200

    finally:
        connection.close()
