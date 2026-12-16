from machine import Pin
from time import sleep

IN1 = Pin(26, Pin.OUT)
IN2 = Pin(25, Pin.OUT)
IN3 = Pin(33, Pin.OUT)
IN4 = Pin(32, Pin.OUT)

def mover(a, b, c, d):
    IN1.value(a)
    IN2.value(b)
    IN3.value(c)
    IN4.value(d)

print("Probando avance...")
mover(1, 0, 1, 0)
sleep(2)
mover(0, 0, 0, 0)
sleep(1)

print("Probando retroceso...")
mover(0, 1, 0, 1)
sleep(2)
mover(0, 0, 0, 0)
print("Prueba motriz terminada.")
