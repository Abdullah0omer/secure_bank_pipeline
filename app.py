from flask import Flask, jsonify, request

app = Flask(__name__)
accounts = {"1001": 5000, "1002": 3000}  # بيانات وهمية

@app.get("/balance/<account_id>")
def balance(account_id):
    if account_id not in accounts:
        return jsonify(error="account not found"), 404
    return jsonify(account=account_id, balance=accounts[account_id])

@app.post("/transfer")
def transfer():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="invalid request"), 400
    src, dst, amount = data.get("from"), data.get("to"), data.get("amount")
    if not (isinstance(src, str) and isinstance(dst, str)
            and src in accounts and dst in accounts and src != dst):
        return jsonify(error="invalid accounts"), 400
    if type(amount) is not int or amount <= 0 or amount > accounts[src]:
        return jsonify(error="invalid amount"), 400
    accounts[src] -= amount
    accounts[dst] += amount
    return jsonify(status="success")