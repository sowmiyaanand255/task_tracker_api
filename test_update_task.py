
import urllib.request
import urllib.error
import json

login_url = "http://127.0.0.1:5000/auth/login"

login_data = {
    "email": "sowmiya@example.com",
    "password": "python123"
}

login_request = urllib.request.Request(
    login_url,
    data=json.dumps(login_data).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    login_response = urllib.request.urlopen(login_request)
    login_result = json.loads(login_response.read().decode("utf-8"))

    token = login_result["access_token"]

    task_id = 2
    task_url = f"http://127.0.0.1:5000/tasks/{task_id}"

    update_data = {
        "title": "Updated Python Assignment",
        "description": "Testing the update task API",
        "status": "in_progress",
        "priority": "high"
    }

    update_request = urllib.request.Request(
        task_url,
        data=json.dumps(update_data).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + token
        },
        method="PUT"
    )

    response = urllib.request.urlopen(update_request)

    print("Status Code:", response.status)
    print("Response:", response.read().decode("utf-8"))

except urllib.error.HTTPError as error:
    print("Status Code:", error.code)
    print("Response:", error.read().decode("utf-8"))
