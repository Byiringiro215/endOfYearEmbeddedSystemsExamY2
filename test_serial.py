import serial

try:
    ser = serial.Serial("COM7", 9600, timeout=1)
    print("SUCCESS: Port opened")
    ser.close()
except Exception as e:
    print("ERROR:", e)