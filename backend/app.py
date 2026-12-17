import os
import socket
import time

from datetime import datetime, timezone
from flask import Flask, jsonify


app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "v1")
HOSTNAME = socket.gethostname()
START_TIME = time.monotonic()


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/ready")
def ready():
    if os.path.exists("/tmp/api-not-ready"):
        return jsonify({
            "status": "not ready"
        }), 503

    return jsonify({"status": "ready"})


@app.get("/api/info")
def info():
    return jsonify({
        "service": "cloud-api",
        "version": VERSION,
        "hostname": HOSTNAME,
        "uptime": round(
            time.monotonic() - START_TIME, 2
        ),
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    })


@app.get("/api/orders")
def orders():
    return jsonify([
        {
            "id": 1,
            "product": "Cloud Server",
            "status": "active"
        },
        {
            "id": 2,
            "product": "Object Storage",
            "status": "active"
        }
    ])


@app.get("/api/slow")
def slow():
    time.sleep(5)

    return jsonify({
        "status": "completed",
        "version": VERSION,
        "hostname": HOSTNAME
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8000
    )
