import os
import socket
import time
from datetime import datetime, timezone

from flask import Flask, jsonify, Response, request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

HOSTNAME = socket.gethostname()
START_TIME = time.time()

REQUEST_COUNT = Counter(
    "resilioops_http_requests_total",
    "Total HTTP requests handled by ResilioOps",
    ["method", "endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "resilioops_http_request_duration_seconds",
    "Duration of HTTP requests in seconds",
    ["endpoint"]
)


@app.before_request
def start_timer():
    request.start_time = time.perf_counter()


@app.after_request
def record_metrics(response):
    # Avoid recording the metrics scrape itself.
    if request.path == "/metrics":
        return response

    duration = time.perf_counter() - request.start_time

    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.url_rule.rule if request.url_rule else "unknown",
        status=str(response.status_code)
    ).inc()

    REQUEST_LATENCY.labels(
        endpoint=request.url_rule.rule if request.url_rule else "unknown"
    ).observe(duration)

    return response


@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>ResilioOps | Cloud Infrastructure</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #101827;
                color: white;
                text-align: center;
                padding: 70px 20px;
            }
            h1 { color: #64e0b3; font-size: 42px; }
            p { color: #cbd5e1; }
            .card {
                background: #1e293b;
                border-radius: 12px;
                padding: 25px;
                max-width: 520px;
                margin: 30px auto;
            }
            .online { color: #64e0b3; }
            a { color: #93c5fd; }
        </style>
    </head>
    <body>
        <h1>ResilioOps</h1>
        <p>AWS Infrastructure Monitoring &amp; Automated Self-Healing</p>

        <div class="card">
            <h2 class="online">Application Online</h2>
            <p>Infrastructure health monitoring enabled</p>
            <p>Server: HOSTNAME_PLACEHOLDER</p>
            <p><a href="/health">Health Check</a></p>
            <p><a href="/api/status">API Status</a></p>
        </div>
    </body>
    </html>
    """.replace("HOSTNAME_PLACEHOLDER", HOSTNAME)


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "ResilioOps",
        "hostname": HOSTNAME
    }), 200


@app.route("/api/status")
def api_status():
    return jsonify({
        "application": "ResilioOps",
        "status": "running",
        "hostname": HOSTNAME,
        "uptime_seconds": round(time.time() - START_TIME, 2),
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="127.0.0.1", port=port, debug=False)
