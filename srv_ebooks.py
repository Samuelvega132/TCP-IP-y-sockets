from flask import Flask, jsonify, request
import uuid

app = Flask(__name__)

# Base de datos en memoria del servidor
RECURSOS = {
    "/libros/1": {"titulo": "Sistemas Distribuidos 101", "precio": 25.0},
    "/libros/2": {"titulo": "El mito del mes hombre", "precio": 30.0}
}

# --- RUTAS REST (INTERFAZ UNIFORME) ---

# GET: Obtener un libro específico
@app.route('/libros/<id_libro>', methods=['GET'])
def get_libro(id_libro):
    url = f"/libros/{id_libro}"
    if url in RECURSOS:
        return jsonify(RECURSOS[url]), 200
    return jsonify({"error": "404 Not Found"}), 404

# DELETE: Eliminar un libro
@app.route('/libros/<id_libro>', methods=['DELETE'])
def delete_libro(id_libro):
    url = f"/libros/{id_libro}"
    if url in RECURSOS:
        del RECURSOS[url]
        return jsonify({"status": "200 OK", "mensaje": "Recurso eliminado"}), 200
    return jsonify({"error": "404 Not Found"}), 404

# POST: Crear un pedido
@app.route('/pedidos', methods=['POST'])
def crear_pedido():
    parametros = request.json
    id_pedido = str(uuid.uuid4())[:8]
    nueva_url = f"/pedidos/{id_pedido}"
    
    RECURSOS[nueva_url] = {
        "libro_id": parametros.get("libro_id"),
        "cantidad": parametros.get("cantidad"),
        "estado": "creado"
    }
    return jsonify({"status": "201 Created", "url_recurso": nueva_url}), 201

# PUT: Modificar un pedido existente
@app.route('/pedidos/<id_pedido>', methods=['PUT'])
def actualizar_pedido(id_pedido):
    url = f"/pedidos/{id_pedido}"
    if url in RECURSOS:
        parametros = request.json
        RECURSOS[url].update(parametros)
        return jsonify({"status": "200 OK", "recurso": RECURSOS[url]}), 200
    return jsonify({"error": "404 Not Found"}), 404

# GET: Obtener el estado de un pedido
@app.route('/pedidos/<id_pedido>', methods=['GET'])
def get_pedido(id_pedido):
    url = f"/pedidos/{id_pedido}"
    if url in RECURSOS:
        return jsonify(RECURSOS[url]), 200
    return jsonify({"error": "404 Not Found"}), 404

if __name__ == "__main__":
    print("[SERVER] Levantando Servidor de Ebooks en el puerto 8080...")
    # Levanta el servicio en el puerto 8080
    app.run(port=8080, debug=False)