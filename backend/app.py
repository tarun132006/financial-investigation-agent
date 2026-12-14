
from flask import Flask, jsonify, request
from database.database import initialize_database, get_connection


def create_app(test_config=None):
    app = Flask(__name__)

    app.config["DATABASE"] = "database/finance.db"

    if test_config:
        app.config.update(test_config)

    initialize_database(app.config["DATABASE"])

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "message": "Financial Investigation Agent Backend",
            "status": "running"
        })

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "healthy"})

    @app.route("/transaction", methods=["POST"])
    def add_transaction():
        data = request.get_json(silent=True) or {}

        required = ["id", "amount", "invoice_amount"]

        if not all(key in data for key in required):
            return jsonify({"error": "Missing transaction fields"}), 400

        try:
            amount = float(data["amount"])
            invoice_amount = float(data["invoice_amount"])

            if amount < 0 or invoice_amount < 0:
                raise ValueError()

        except (ValueError, TypeError):
            return jsonify({"error": "Amounts must be non-negative numbers"}), 400

        with get_connection(app.config["DATABASE"]) as conn:
            conn.execute("""
                INSERT OR REPLACE INTO transactions
                (id, amount, invoice_amount)
                VALUES (?, ?, ?)
            """, (str(data["id"]), amount, invoice_amount))

        return jsonify({
            "message": "Transaction saved successfully",
            "id": str(data["id"])
        }), 201

    @app.route("/transaction/<transaction_id>", methods=["GET"])
    def get_transaction(transaction_id):
        with get_connection(app.config["DATABASE"]) as conn:
            row = conn.execute("""
                SELECT id, amount, invoice_amount
                FROM transactions
                WHERE id = ?
            """, (transaction_id,)).fetchone()

        if row is None:
            return jsonify({"error": "Transaction not found"}), 404

        return jsonify({
            "id": row[0],
            "amount": row[1],
            "invoice_amount": row[2]
        })

    return app


app = create_app()

if __name__ == "__main__":
    app.run(port=5000, debug=True)
