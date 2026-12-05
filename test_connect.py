import serial

PORT = "COM3"
BAUDRATE = 500000

connect = serial.Serial(PORT, BAUDRATE, timeout=1)
print ("Connected to", PORT)
print("Poort open:", connect.is_open)
connect.close()
print("Poort gesloten:", connect.is_open)
