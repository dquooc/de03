from flask import Flask
import pymysql
import os

app = Flask(__name__)

@app.route("/")
def index():
    db = pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "123456"),
        database=os.getenv("DB_NAME", "qluser")
    )
    cur = db.cursor()
    cur.execute("SELECT * FROM user")
    rows = cur.fetchall()
    db.close()
    s = "<h1>Danh sach user</h1><table border='1'>"
    s += "<tr><th>ID</th><th>Name</th></tr>"
    for id, name in rows:
        s += f"<tr><td>{id}</td><td>{name}</td></tr>"
    return s + "</table>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)