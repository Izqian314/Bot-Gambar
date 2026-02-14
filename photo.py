import requests
import base64
import os

REVE_API_KEY = API KEY MU

HEADERS = {
    "Authorization": f"Bearer {REVE_API_KEY}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

def generate_image(prompt):
    payload = {
        "prompt": prompt,
        "aspect_ratio": "1:1",
        "version": "latest"
    }

    response = requests.post(
        "https://api.reve.com/v1/image/create",
        headers=HEADERS,
        json=payload
    )

    response.raise_for_status()
    data = response.json()

    if data.get("content_violation"):
        return None, "Prompt melanggar kebijakan REVE"

    image_bytes = base64.b64decode(data["image"])
    return image_bytes, None
