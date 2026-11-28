
import os
import socket
import time
from datetime import datetime, timezone

from flask import (
    Flask,
    jsonify,
    Response,
    request,
    render_template,
)
from prometheus_client import (
    Counter,
    Histogram,
    generate_latest,
    CONTENT_TYPE_LATEST,
)

# Initialize Flask application
app = Flask(__name__)

# Application instance information
HOSTNAME = socket.gethostname()
START_TIME = time.time()

# Prometheus metrics
REQUEST_COUNT = Counter(
    "resilioops_http_requests_total",
    "Total HTTP requests handled by ResilioOps",
    ["method", "endpoint", "status"],
)

REQUEST_LATENCY = Histogram(
    "resilioops_http_request_duration_seconds",
    "Duration of HTTP requests in seconds",
    ["endpoint"],
)


# Start tracking request duration
@app.before_request
def start_timer():
    request.start_time = time.perf_counter()


# Record request metrics after each response
@app.after_request
def record_metrics(response):
    # Do not count Prometheus scrape requests
    if request.path == "/metrics":
        return response

    duration = (
        time.perf_counter() - request.start_time
    )

    endpoint = (
        request.url_rule.rule
        if request.url_rule
        else "unknown"
    )

    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=endpoint,
        status=str(response.status_code),
    ).inc()

    REQUEST_LATENCY.labels(
        endpoint=endpoint,
    ).observe(duration)

    return response


# Main dashboard
@app.route("/")
def home():
    return render_template("index.html")


# Health check for AWS Application Load Balancer
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "ResilioOps",
        "hostname": HOSTNAME,
    }), 200


# Application status API
@app.route("/api/status")
def api_status():
    return jsonify({
        "application": "ResilioOps",
        "status": "running",
        "hostname": HOSTNAME,
        "uptime_seconds": round(
            time.time() - START_TIME, 2
        ),
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
    }), 200


# Prometheus metrics endpoint
@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST,
    )


# Local development server
if __name__ == "__main__":
    port = int(
        os.environ.get("PORT", 8000)
    )

    app.run(
        host="127.0.0.1",
        port=port,
        debug=False,
    )
