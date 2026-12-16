import urllib.request
import json

url = "http://127.0.0.1:5000/auth/register"

data = {
    "name": "Sowmiya",
    "email": "sowmiya@example.com",
    "password": "python123"
}

request = urllib.request.Request(
    url,
    data=json.dumps(data).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    response = urllib.request.urlopen(request)
    print("Status Code:", response.status)
    print("Response:", response.read().decode("utf-8"))

except urllib.error.HTTPError as error:
    print("Status Code:", error.code)
    print("Response:", error.read().decode("utf-8"))