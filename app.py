from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os

from busquedas import (
    ejecutar_dfs,
    ejecutar_bfs,
    ejecutar_dfs_iterativo
)

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/api/busquedas/todas", methods=["POST"])
def ejecutar_todas():
    data = request.get_json() or {}

    estado_inicial = data.get("estado_inicial", [4, 2, 3, 1])
    solucion_puzzle = data.get("solucion_puzzle", [1, 2, 3, 4])

    resultado_dfs = ejecutar_dfs(estado_inicial, solucion_puzzle)
    resultado_bfs = ejecutar_bfs(estado_inicial, solucion_puzzle)
    resultado_dfs_iterativo = ejecutar_dfs_iterativo(
        estado_inicial,
        solucion_puzzle
    )

    return jsonify({
        "dfs_recursivo": resultado_dfs,
        "bfs": resultado_bfs,
        "dfs_iterativo": resultado_dfs_iterativo
    })


@app.route("/api/busquedas/dfs", methods=["POST"])
def dfs():
    data = request.get_json() or {}

    estado_inicial = data.get("estado_inicial", [4, 2, 3, 1])
    solucion = data.get("solucion", [1, 2, 3, 4])

    return jsonify(ejecutar_dfs(estado_inicial, solucion))


@app.route("/api/busquedas/bfs", methods=["POST"])
def bfs():
    data = request.get_json() or {}

    estado_inicial = data.get("estado_inicial", [4, 2, 3, 1])
    solucion = data.get("solucion", [1, 2, 3, 4])

    return jsonify(ejecutar_bfs(estado_inicial, solucion))


@app.route("/api/busquedas/dfs-iterativo", methods=["POST"])
def dfs_iterativo():
    data = request.get_json() or {}

    estado_inicial = data.get("estado_inicial", [4, 2, 3, 1])
    solucion = data.get("solucion", [1, 2, 3, 4])

    return jsonify(ejecutar_dfs_iterativo(estado_inicial, solucion))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", debug=True, port=port)