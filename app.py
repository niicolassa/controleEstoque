import sqlite3
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")
DB = "estoque.db"

def init_db():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS produtos (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, quantidade INTEGER NOT NULL)"
    )
    con.commit()
    con.close()

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/produtos", methods=["GET"])
def listar():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT id, nome, quantidade FROM produtos")
    rows = cur.fetchall()
    con.close()
    return jsonify([{"id": r[0], "nome": r[1], "quantidade": r[2]} for r in rows])

@app.route("/produtos", methods=["POST"])
def criar():
    data = request.json
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute(
        "INSERT INTO produtos (nome, quantidade) VALUES (?, ?)",
        (data["nome"], data["quantidade"])
    )
    con.commit()
    con.close()
    return jsonify({"status": "ok"})

@app.route("/produtos/<int:id>", methods=["PUT"])
def atualizar(id):
    data = request.json
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute(
        "UPDATE produtos SET nome=?, quantidade=? WHERE id=?",
        (data["nome"], data["quantidade"], id)
    )
    con.commit()
    con.close()
    return jsonify({"status": "ok"})

@app.route("/produtos/<int:id>", methods=["DELETE"])
def deletar(id):
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("DELETE FROM produtos WHERE id=?", (id,))
    con.commit()
    con.close()
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
