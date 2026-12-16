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
    token = json.loads(
        login_response.read().decode("utf-8")
    )["access_token"]

    task_id = 2  # Change this to the task ID you want to delete.

    delete_request = urllib.request.Request(
        f"http://127.0.0.1:5000/tasks/{task_id}",
        headers={"Authorization": "Bearer " + token},
        method="DELETE"
    )

    response = urllib.request.urlopen(delete_request)

    print("Status Code:", response.status)
    print("Response:", response.read().decode("utf-8"))

except urllib.error.HTTPError as error:
    print("Status Code:", error.code)
    print("Response:", error.read().decode("utf-8"))