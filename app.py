from flask import Flask
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h1>Flask CI/CD App Running on RHEL 10</h1>
    <p>Host: {socket.gethostname()}</p>
    <p>Status: Automated Deployment via Jenkins</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
