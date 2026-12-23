import time
from flask import Flask, jsonify, request, g, Response
from prometheus_client import (
    Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
)

app = Flask(__name__)
accounts = {"1001": 5000, "1002": 3000}  # fake data

REQUESTS = Counter("http_requests_total", "Total HTTP requests",
                   ["method", "endpoint", "status"])
LATENCY = Histogram("http_request_duration_seconds",
                    "Request latency in seconds", ["endpoint"])
TRANSFERS = Counter("bank_transfers_total", "Transfers by result", ["result"])


@app.before_request
def start_timer():
    g.start = time.time()


@app.after_request
def record_metrics(resp):
    if request.path != "/metrics":
        endpoint = request.url_rule.rule if request.url_rule else "unmatched"
        REQUESTS.labels(request.method, endpoint, resp.status_code).inc()
        LATENCY.labels(endpoint).observe(time.time() - g.start)
    return resp


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


@app.get("/balance/<account_id>")
def balance(account_id):
    if account_id not in accounts:
        return jsonify(error="account not found"), 404
    return jsonify(account=account_id, balance=accounts[account_id])


def failed(message):
    TRANSFERS.labels("failed").inc()
    return jsonify(error=message), 400


@app.post("/transfer")
def transfer():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return failed("invalid request")
    src, dst, amount = data.get("from"), data.get("to"), data.get("amount")
    if not (isinstance(src, str) and isinstance(dst, str)
            and src in accounts and dst in accounts and src != dst):
        return failed("invalid accounts")
    if type(amount) is not int or amount <= 0 or amount > accounts[src]:
        return failed("invalid amount")
    accounts[src] -= amount
    accounts[dst] += amount
    TRANSFERS.labels("success").inc()
    return jsonify(status="success")
