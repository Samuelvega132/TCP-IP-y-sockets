import requests

BASE_URL_EBOOKS = "http://localhost:8080"
BASE_URL_NOTIF = "http://localhost:8081"

if __name__ == "__main__":
    print("--- DEMOSTRACIÓN 2: INTERFAZ UNIFORME REAL (A través de Sockets HTTP) ---")
    
    # 1. GET - Consultar el libro 1
    res_get = requests.get(f"{BASE_URL_EBOOKS}/libros/1")
    print(f"[Cliente] Recurso obtenido (GET): {res_get.json()}")
    
    # 2. POST - Crear un nuevo pedido
    datos_pedido = {"libro_id": "1", "cantidad": 2}
    res_post = requests.post(f"{BASE_URL_EBOOKS}/pedidos", json=datos_pedido)
    datos_res_post = res_post.json()
    print(f"[Cliente] Resultado POST: {datos_res_post}")
    
    # Extraemos la ruta relativa del pedido (ej: /pedidos/abc12345)
    ruta_pedido = datos_res_post.get("url_recurso")
    
    # 3. PUT - Modificar el estado del pedido a pagado
    datos_actualizacion = {"libro_id": "1", "cantidad": 2, "estado": "pagado"}
    res_put = requests.put(f"{BASE_URL_EBOOKS}{ruta_pedido}", json=datos_actualizacion)
    print(f"[Cliente] Resultado PUT: {res_put.json()}")
    
    # 4. DELETE - Eliminar el libro 2
    res_delete = requests.delete(f"{BASE_URL_EBOOKS}/libros/2")
    print(f"[Cliente] Resultado DELETE: {res_delete.json()}")
    
    # 5. GET de verificación - Comprobar que el libro 2 ya no existe
    res_verif = requests.get(f"{BASE_URL_EBOOKS}/libros/2")
    print(f"[Cliente] Verificación GET post-borrado: {res_verif.json()}")
    
    # =====================================================================
    # EJERCICIO 3: COMPOSICIÓN DE MICROSERVICIOS REALS
    # =====================================================================
    print("\n--- EJERCICIO 3: COMPOSICIÓN POR RED REALS ---")
    
    # Solicitamos los datos actuales del pedido al servidor de ebooks
    pedido_actualizado = requests.get(f"{BASE_URL_EBOOKS}{ruta_pedido}").json()
    
    # Enviamos los datos al microservicio de notificaciones por su propio puerto (8081)
    payload_notificacion = {
        "email": "samuel.vega@puce.edu.ec",
        "datos_pedido": pedido_actualizado
    }
    res_notif = requests.post(f"{BASE_URL_NOTIF}/enviar-confirmacion", json=payload_notificacion)
    print(f"[Cliente] Respuesta del Microservicio de Notificaciones: {res_notif.json()}")

    # =====================================================================
    # EJERCICIO 4: ANÁLISIS CRÍTICO EN RUNTIME
    # =====================================================================
    print("\n--- EJERCICIO 4: ANÁLISIS CRÍTICO EN RUNTIME ---")
    res_404 = requests.get(f"{BASE_URL_EBOOKS}/libros/999")
    print(f"[Cliente] Petición a /libros/999 en ejecución: Código HTTP {res_404.status_code} -> {res_404.json()}")