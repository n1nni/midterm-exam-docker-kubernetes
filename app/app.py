import os

from flask import Flask, jsonify

import mysql.connector

app = Flask(__name__)

def get_env(name, default=None):

    value = os.getenv(name, default)

    if not value:

        raise ValueError(f"Missing environment variable: {name}")

    return value

@app.get("/health")

def health():

    return jsonify(status="ok")

@app.get("/db")

def db():

    try:

        conn = mysql.connector.connect(

            host=get_env("DB_HOST"),

            port=int(get_env("DB_PORT", "3306")),

            user=get_env("DB_USER"),

            password=get_env("DB_PASS"),

            database=get_env("DB_NAME"),

            connection_timeout=3

        )

        cur = conn.cursor()

        cur.execute("SELECT 1;")

        result = cur.fetchone()[0]

        cur.close()

        conn.close()

        return jsonify(db="ok", result=result)

    except Exception as e:

        return jsonify(db="error", message=str(e)), 500

if __name__ == "__main__":

    app.run(host="0.0.0.0", port=8000)
