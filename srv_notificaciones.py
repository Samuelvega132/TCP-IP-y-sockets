from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/enviar-confirmacion', methods=['POST'])
def enviar_confirmacion():
    datos = request.json
    email = datos.get("email")
    datos_pedido = datos.get("datos_pedido")
    
    # Simulación física de la acción de notificar
    print(f"\n[SOCKET - NOTIFICACIONES] 📧 Enviando correo a: {email}")
    print(f"[SOCKET - NOTIFICACIONES] ¡Tu pedido ha sido procesado con éxito!")
    print(f"[SOCKET - NOTIFICACIONES] Datos recibidos por red: {datos_pedido}")
    
    return jsonify({"status": "200 OK", "notificacion": "Enviada con éxito desde el puerto 8081"}), 200

if __name__ == "__main__":
    print("[SERVER] Levantando Microservicio de Notificaciones en el puerto 8081...")
    app.run(port=8081, debug=False)