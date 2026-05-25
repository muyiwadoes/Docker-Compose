from flask import Flask, jsonify
import psycopg2
import os

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")

@app.route("/")
def home():
    return jsonify({"message": "Hello, Topnuch API is running"})

@app.route("/health")
def health():
    try:
        import psycopg2.pool

        pool = psycopg2.pool.SimpleConnectionPool(1, 10, DATABASE_URL)
        conn.close()
        conn = pool.getconn()
        pool.putconn(conn)
        return jsonify({"status": "ok", "db": "connected"})
    except Exception as e:
        return jsonify({"status": "error", "db": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)