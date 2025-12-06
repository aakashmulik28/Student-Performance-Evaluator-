#!/usr/bin/env python
# -*- coding: utf-8 -*-

import openpyxl
my_wb = openpyxl.Workbook()
my_sheet = my_wb.active
import serial
import os
import hashlib
from pyfingerprint.pyfingerprint import PyFingerprint
from pyfingerprint.pyfingerprint import FINGERPRINT_CHARBUFFER1
import time
port = serial.Serial("COM4", baudrate=9600,timeout=1)
#s = serial.Serial('COM4',9600)
x=input("enter subject name")
print(x)
e=open("attendance.doc","a")
e.writelines(x+"\n")
sub=(x)
e.close()
## Search for a finger
##

## Tries to initialize the sensor
try:
    f = PyFingerprint('COM6', 57600, 0xFFFFFFFF, 0x00000000)

    if ( f.verifyPassword() == False ):
        raise ValueError('The given fingerprint sensor password is wrong!')

except Exception as e:
    print('The fingerprint sensor could not be initialized!')
    print('Exception message: ' + str(e))
    exit(1)

## Gets some sensor information
print('Currently used templates: ' + str(f.getTemplateCount()) +'/'+ str(f.getStorageCapacity()))

## Tries to search the finger and calculate hash
while 1:
 try:
    print('Waiting for finger...')

    ## Wait that finger is read
    while ( f.readImage() == False ):
        pass

    ## Converts read image to characteristics and stores it in charbuffer 1
    f.convertImage(FINGERPRINT_CHARBUFFER1)

    ## Searchs template
    result = f.searchTemplate()

    positionNumber = result[0]
    accuracyScore = result[1]

    if ( positionNumber == -1 ):
        print('No match found!')
        #exit(0)
    else:
        #print("attendence is registered thankyou")
        #s.write(b'1')
        #print("data sent")
        #serial.close()
        print(str(positionNumber))
        print('The accuracy score is: ' + str(accuracyScore))
        x=(str(positionNumber))
        print(x)
        if(positionNumber==0):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A1']
         c6.value = timehhmmss
         c7 = my_sheet['B1']
         c7.value = date
         c8 = my_sheet['C1']
         c8.value = sub
         c9 = my_sheet['D1']
         c9.value = ("1")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==1):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A2']
         c6.value = timehhmmss
         c7 = my_sheet['B2']
         c7.value = date
         c8 = my_sheet['C2']
         c8.value = sub
         c9 = my_sheet['D2']
         c9.value = ("2")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==2):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A3']
         c6.value = timehhmmss
         c7 = my_sheet['B3']
         c7.value = date
         c8 = my_sheet['C3']
         c8.value = sub
         c9 = my_sheet['D3']
         c9.value = ("3")
         my_wb.save("Book2.xlsx")
         e.close()
         port = serial.Serial("COM4", baudrate=9600, timeout=1)
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "student attendence marked successfully"
         msg1=(data1)
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         #port.write(str.encode(msg))
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
         port.close()
        if(positionNumber==3):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A4']
         c6.value = timehhmmss
         c7 = my_sheet['B4']
         c7.value = date
         c8 = my_sheet['C4']
         c8.value = sub
         c9 = my_sheet['D4']
         c9.value = ("4")
         my_wb.save("Book2.xlsx")
         e.close()
         port = serial.Serial("COM4", baudrate=9600, timeout=1)
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "student attendence marked successfully"
         msg1=(data1)
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
         port.close()
        if(positionNumber==4):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A5']
         c6.value = timehhmmss
         c7 = my_sheet['B5']
         c7.value = date
         c8 = my_sheet['C5']
         c8.value = sub
         c9 = my_sheet['D5']
         c9.value = ("5")
         my_wb.save("Book2.xlsx")
         e.close()
         port = serial.Serial("COM4", baudrate=9600, timeout=1)
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "student attendence marked successfully"
         msg1=(data1)
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==5):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A6']
         c6.value = timehhmmss
         c7 = my_sheet['B6']
         c7.value = date
         c8 = my_sheet['C6']
         c8.value = sub
         c9 = my_sheet['D6']
         c9.value = ("6")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
         print("message sent…")
         #port.close()
        if(positionNumber==6):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A7']
         c6.value = timehhmmss
         c7 = my_sheet['B7']
         c7.value = date
         c8 = my_sheet['C7']
         c8.value = sub
         c9 = my_sheet['D7']
         c9.value = ("7")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==7):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A8']
         c6.value = timehhmmss
         c7 = my_sheet['B8']
         c7.value = date
         c8 = my_sheet['C8']
         c8.value = sub
         c9 = my_sheet['D8']
         c9.value = ("8")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==8):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         c6 = my_sheet['A9']
         c6.value = timehhmmss
         c7 = my_sheet['B9']
         c7.value = date
         c8 = my_sheet['C9']
         c8.value = sub
         c9 = my_sheet['D9']
         c9.value = ("9")
         my_wb.save("Book2.xlsx")
         print("user")
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
         e.close()
        if(positionNumber==9):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A10']
         c6.value = timehhmmss
         c7 = my_sheet['B10']
         c7.value = date
         c8 = my_sheet['C10']
         c8.value = sub
         c9 = my_sheet['D10']
         c9.value = ("10")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==10):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A11']
         c6.value = timehhmmss
         c7 = my_sheet['B11']
         c7.value = date
         c8 = my_sheet['C11']
         c8.value = sub
         c9 = my_sheet['D11']
         c9.value = ("11")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==11):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A12']
         c6.value = timehhmmss
         c7 = my_sheet['B12']
         c7.value = date
         c8 = my_sheet['C12']
         c8.value = sub
         c9 = my_sheet['D12']
         c9.value = ("12")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==12):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A13']
         c6.value = timehhmmss
         c7 = my_sheet['B13']
         c7.value = date
         c8 = my_sheet['C13']
         c8.value = sub
         c9 = my_sheet['D13']
         c9.value = ("13")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==13):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A14']
         c6.value = timehhmmss
         c7 = my_sheet['B14']
         c7.value = date
         c8 = my_sheet['C14']
         c8.value = sub
         c9 = my_sheet['D14']
         c9.value = ("14")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==14):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A15']
         c6.value = timehhmmss
         c7 = my_sheet['B15']
         c7.value = date
         c8 = my_sheet['C15']
         c8.value = sub
         c9 = my_sheet['D15']
         c9.value = ("15")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==15):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A16']
         c6.value = timehhmmss
         c7 = my_sheet['B16']
         c7.value = date
         c8 = my_sheet['C16']
         c8.value = sub
         c9 = my_sheet['D16']
         c9.value = ("16")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==16):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines("user"+"\n")
         print("user")
         c6 = my_sheet['A17']
         c6.value = timehhmmss
         c7 = my_sheet['B17']
         c7.value = date
         c8 = my_sheet['C17']
         c8.value = sub
         c9 = my_sheet['D17']
         c9.value = ("17")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==17):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A18']
         c6.value = timehhmmss
         c7 = my_sheet['B18']
         c7.value = date
         c8 = my_sheet['C18']
         c8.value = sub
         c9 = my_sheet['D18']
         c9.value = ("18")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==18):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A19']
         c6.value = timehhmmss
         c7 = my_sheet['B19']
         c7.value = date
         c8 = my_sheet['C19']
         c8.value = sub
         c9 = my_sheet['D19']
         c9.value = ("19")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==19):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A20']
         c6.value = timehhmmss
         c7 = my_sheet['B20']
         c7.value = date
         c8 = my_sheet['C20']
         c8.value = sub
         c9 = my_sheet['D20']
         c9.value = ("20")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==20):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A21']
         c6.value = timehhmmss
         c7 = my_sheet['B21']
         c7.value = date
         c8 = my_sheet['C21']
         c8.value = sub
         c9 = my_sheet['D21']
         c9.value = ("21")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==21):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A22']
         c6.value = timehhmmss
         c7 = my_sheet['B22']
         c7.value = date
         c8 = my_sheet['C22']
         c8.value = sub
         c9 = my_sheet['D22']
         c9.value = ("22")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==22):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A23']
         c6.value = timehhmmss
         c7 = my_sheet['B23']
         c7.value = date
         c8 = my_sheet['C23']
         c8.value = sub
         c9 = my_sheet['D23']
         c9.value = ("23")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==23):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A24']
         c6.value = timehhmmss
         c7 = my_sheet['B24']
         c7.value = date
         c8 = my_sheet['C24']
         c8.value = sub
         c9 = my_sheet['D24']
         c9.value = ("24")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==24):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A25']
         c6.value = timehhmmss
         c7 = my_sheet['B25']
         c7.value = date
         c8 = my_sheet['C25']
         c8.value = sub
         c9 = my_sheet['D25']
         c9.value = ("25")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==25):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A26']
         c6.value = timehhmmss
         c7 = my_sheet['B26']
         c7.value = date
         c8 = my_sheet['C26']
         c8.value = sub
         c9 = my_sheet['D26']
         c9.value = ("26")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==26):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A27']
         c6.value = timehhmmss
         c7 = my_sheet['B27']
         c7.value = date
         c8 = my_sheet['C27']
         c8.value = sub
         c9 = my_sheet['D27']
         c9.value = ("27")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==27):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A28']
         c6.value = timehhmmss
         c7 = my_sheet['B28']
         c7.value = date
         c8 = my_sheet['C28']
         c8.value = sub
         c9 = my_sheet['D28']
         c9.value = ("28")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==28):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A29']
         c6.value = timehhmmss
         c7 = my_sheet['B29']
         c7.value = date
         c8 = my_sheet['C29']
         c8.value = sub
         c9 = my_sheet['D29']
         c9.value = ("29")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==29):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A30']
         c6.value = timehhmmss
         c7 = my_sheet['B30']
         c7.value = date
         c8 = my_sheet['C30']
         c8.value = sub
         c9 = my_sheet['D30']
         c9.value = ("30")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==30):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A31']
         c6.value = timehhmmss
         c7 = my_sheet['B31']
         c7.value = date
         c8 = my_sheet['C31']
         c8.value = sub
         c9 = my_sheet['D31']
         c9.value = ("31")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==31):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A32']
         c6.value = timehhmmss
         c7 = my_sheet['B32']
         c7.value = date
         c8 = my_sheet['C32']
         c8.value = sub
         c9 = my_sheet['D32']
         c9.value = ("32")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==32):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A33']
         c6.value = timehhmmss
         c7 = my_sheet['B33']
         c7.value = date
         c8 = my_sheet['C33']
         c8.value = sub
         c9 = my_sheet['D33']
         c9.value = ("33")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
        if(positionNumber==33):
         e=open("attendance.doc","a")
         e.writelines(x+" ")
         timehhmmss=time.strftime('%H/%M/%S')
         e.writelines(timehhmmss+" ")
         date=time.strftime('%d/%m/%y')
         e.writelines(date)
         e.writelines(" user"+"\n")
         print("user")
         c6 = my_sheet['A34']
         c6.value = timehhmmss
         c7 = my_sheet['B34']
         c7.value = date
         c8 = my_sheet['C34']
         c8.value = sub
         c9 = my_sheet['D34']
         c9.value = ("34")
         my_wb.save("Book2.xlsx")
         e.close()
         port.write(b'A\r')
         rcv = port.read(10)
         print(rcv)
         time.sleep(1)
         port.write(b"AT+CMGF=1\r")
         print("text Mode Enabled…")
         time.sleep(3)
         port.write(b'AT+CMGS="7666420928"\r')
         msg = "attendence marked successfully"
         print("sending message….")
         time.sleep(3)
         port.reset_output_buffer()
         time.sleep(1)
         port.write(str.encode(msg+chr(26)))
         time.sleep(3)
         print("message sent…")
         
        
    ## Loads the found template to charbuffer 1
    f.loadTemplate(positionNumber, FINGERPRINT_CHARBUFFER1)

    ## Downloads the characteristics of template loaded in charbuffer 1
    characterics = str(f.downloadCharacteristics(FINGERPRINT_CHARBUFFER1)).encode('utf-8')

    ## Hashes characteristics of template
    print('SHA-2 hash of template: ' + hashlib.sha256(characterics).hexdigest())

 except Exception as e:
    #print('Operation failed!')
    #print('Exception message: ' + str(e))
    print("waiting for finger")
    #exit(1)
