import network
import socket
from machine import Pin

# Pines de control conectados al módulo L298N (IN1, IN2, IN3, IN4)
IN1 = Pin(26, Pin.OUT)
IN2 = Pin(25, Pin.OUT)
IN3 = Pin(33, Pin.OUT)
IN4 = Pin(32, Pin.OUT)

estado_actual = "PARADO"

def parar():
    global estado_actual
    IN1.off()
    IN2.off()
    IN3.off()
    IN4.off()
    estado_actual = "PARADO"

def avanzar():
    global estado_actual
    IN1.on()
    IN2.off()
    IN3.on()
    IN4.off()
    estado_actual = "AVANZANDO"

def atras():
    global estado_actual
    IN1.off()
    IN2.on()
    IN3.off()
    IN4.on()
    estado_actual = "RETROCEDIENDO"

def izquierda():
    global estado_actual
    IN1.off()
    IN2.on()
    IN3.on()
    IN4.off()
    estado_actual = "GIRANDO IZQUIERDA"

def derecha():
    global estado_actual
    IN1.on()
    IN2.off()
    IN3.off()
    IN4.on()
    estado_actual = "GIRANDO DERECHA"

parar()

# Configurar punto de acceso Wi-Fi (Access Point)
ap = network.WLAN(network.AP_IF)
ap.active(True)
ap.config(essid="Oktopus_RC", password="12345678")

while not ap.active():
    pass

ip = ap.ifconfig()[0]
print("Red Wi-Fi activa: Oktopus_RC | Entra a: http://" + ip)

def pagina_web():
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Oktopus RC</title>
  <style>
    body {{ font-family: Arial, sans-serif; background: #14181f; color: #ffffff; text-align: center; padding: 24px; }}
    .estado {{ margin: 12px auto 24px; padding: 10px; max-width: 340px; border-radius: 10px; background: #222936; color: #7dd3fc; }}
    .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; max-width: 360px; margin: 0 auto; }}
    a.btn {{ display: flex; align-items: center; justify-content: center; height: 76px; border-radius: 14px; text-decoration: none; color: #fff; font-weight: bold; background: #2563eb; }}
    a.btn.parar {{ background: #dc2626; }}
  </style>
</head>
<body>
  <h1>Oktopus RC</h1>
  <div class="estado">Estado: <strong>{estado_actual}</strong></div>
  <div class="grid">
    <div></div><a class="btn" href="/avanzar">AVANZAR</a><div></div>
    <a class="btn" href="/izquierda">IZQ</a><a class="btn parar" href="/parar">PARAR</a><a class="btn" href="/derecha">DER</a>
    <div></div><a class="btn" href="/atras">ATRAS</a><div></div>
  </div>
</body>
</html>"""

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("", 80))
s.listen(5)

while True:
    conn, addr = s.accept()
    try:
        peticion = conn.recv(1024).decode("utf-8", "ignore")
        primera_linea = peticion.split("\r\n")[0] if peticion else ""
        if "GET /avanzar" in primera_linea: avanzar()
        elif "GET /atras" in primera_linea: atras()
        elif "GET /izquierda" in primera_linea: izquierda()
        elif "GET /derecha" in primera_linea: derecha()
        elif "GET /parar" in primera_linea: parar()
        
        respuesta = pagina_web()
        conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\nConnection: close\r\n\r\n")
        conn.sendall(respuesta.encode("utf-8"))
    finally:
        conn.close()
