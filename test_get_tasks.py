
import urllib.request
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

    tasks_url = "http://127.0.0.1:5000/tasks"

    tasks_request = urllib.request.Request(
        tasks_url,
        headers={"Authorization": "Bearer " + token},
        method="GET"
    )

    response = urllib.request.urlopen(tasks_request)

    print("Status Code:", response.status)
    print("Response:")

    result = json.loads(response.read().decode("utf-8"))
    print(json.dumps(result, indent=4))

except urllib.error.HTTPError as error:
    print("Status Code:", error.code)
    print("Response:", error.read().decode("utf-8"))
