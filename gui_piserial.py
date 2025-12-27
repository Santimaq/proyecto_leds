import tkinter as tk
import serial
import time

# Cambiá COM6 por el puerto correcto
ser = serial.Serial("COM3", 115200, timeout=1)
time.sleep(2)

def send(cmd):
    ser.write((cmd + "\n").encode())

root = tk.Tk()
root.title("Control LEDs - Raspberry Pi Pico")

root.geometry("300x300")

tk.Button(root, text="LED 1", height=2,
          command=lambda: send("LED1_ON")).pack(fill="x")

tk.Button(root, text="LED 2", height=2,
          command=lambda: send("LED2_ON")).pack(fill="x")

tk.Button(root, text="LED 3", height=2,
          command=lambda: send("LED3_ON")).pack(fill="x")

tk.Button(root, text="Secuencia", height=2,
          command=lambda: send("SECUENCIA")).pack(fill="x")

tk.Button(root, text="Parpadeo", height=2,
          command=lambda: send("PARPADEO")).pack(fill="x")

tk.Button(root, text="Apagar todo", height=2,
          command=lambda: send("ALL_OFF")).pack(fill="x")

root.mainloop()
