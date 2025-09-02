from flask import Flask, render_template_string
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

DB_CONFIG = {
    "host": "127.0.0.1",   
    "port": 3306,
    "user": "root",       
    "password": "password"
}

# Thank you AI, I don't know html!
TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta http-equiv="refresh" content="5"> <!-- auto-refresh every 5s -->
    <title>DB Ping</title>
    <style>
        body { font-family: sans-serif; text-align: center; margin-top: 50px; }
        .ok { color: green; font-size: 1.5em; }
        .fail { color: red; font-size: 1.5em; }
    </style>
</head>
<body>
    <h1>Database Status</h1>
    {% if status %}
        <p class="ok">✅ DB is reachable</p>
    {% else %}
        <p class="fail">❌ Cannot connect to DB</p>
    {% endif %}
</body>
</html>
"""

def ping_db():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            conn.close()
            return True
    except Error:
        return False
    return False

@app.route("/")
def index():
    status = ping_db()
    return render_template_string(TEMPLATE, status=status)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=True)
