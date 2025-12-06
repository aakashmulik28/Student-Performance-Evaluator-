import serial
import time
port = serial.Serial('COM7',9600)

port.write(b'A\r')
time.sleep(1)
port.write(b"AT+CMGF=1\r")
print("text Mode Enabled…")
time.sleep(3)
port.write(b'AT+CMGS="7666420928"\r')
msg = "student attendence marked successfully"
print("sending message….")
time.sleep(3)
port.reset_output_buffer()
time.sleep(1)
port.write(str.encode(msg+chr(26)))
time.sleep(3)
print("message sent…")
