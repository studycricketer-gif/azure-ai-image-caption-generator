from flask import Flask, render_template, request
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

AZURE_ENDPOINT = os.getenv("AZURE_ENDPOINT")
AZURE_KEY = os.getenv("AZURE_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    caption = ""

    if request.method == "POST":
        image = request.files["image"]

        headers = {
            "Ocp-Apim-Subscription-Key": AZURE_KEY,
            "Content-Type": "application/octet-stream"
        }

        params = {
            "visualFeatures": "Description"
        }

        response = requests.post(
            f"{AZURE_ENDPOINT}/vision/v3.2/analyze",
            headers=headers,
            params=params,
            data=image.read()
        )

        result = response.json()

        try:
            caption = result["description"]["captions"][0]["text"]
        except:
            caption = "No caption detected"

    return render_template("index.html", caption=caption)

if __name__ == "__main__":
    app.run(debug=True)