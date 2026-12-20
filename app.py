from flask import Flask
import os

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "v1")

@app.route("/")
def home():
    return f"""
    <html>
        <head><title>GitOps Demo</title></head>
        <body style="font-family: Arial; text-align: center; margin-top: 100px;">
            <h1>GitOps CI/CD Project</h1>
            <h2>Application Version: {APP_VERSION}</h2>
            <p>Deployed using Kubernetes and Argo CD</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy", "version": APP_VERSION}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
