from machine import Pin
from time import sleep

IN1 = Pin(26, Pin.OUT)
IN2 = Pin(25, Pin.OUT)
IN3 = Pin(33, Pin.OUT)
IN4 = Pin(32, Pin.OUT)

def avanzar():
    IN1.off() # Ajusta según el sentido real  motores
    IN2.on()
    IN3.on()
    IN4.off()

def parar():
    IN1.off()
    IN2.off()
    IN3.off()
    IN4.off()

print("Iniciando avance de 20 segundos...")
avanzar()
sleep(20)
parar()
print("Prueba finalizada.")
