#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
PyFingerprint
Copyright (C) 2015 Bastian Raschke <bastian.raschke@posteo.de>
All rights reserved.

"""
import serial
import hashlib
from pyfingerprint.pyfingerprint import PyFingerprint
from pyfingerprint.pyfingerprint import FINGERPRINT_CHARBUFFER1
import time
s = serial.Serial('COM5',9600)
x=input("enter subject name")
print(x)
e=open("attendance.doc","a")
e.writelines(x+"\n")
e.close()
## Search for a finger
##

## Tries to initialize the sensor
try:
    f = PyFingerprint('COM3', 57600, 0xFFFFFFFF, 0x00000000)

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
        print(str(positionNumber))
        print('The accuracy score is: ' + str(accuracyScore))
        x=(str(positionNumber))
        print(x)
        e=open("attendance.doc","a")
        e.writelines(x+" ")
        timehhmmss=time.strftime('%H/%M/%S')
        e.writelines(timehhmmss+" ")
        date=time.strftime('%d/%m/%y')
        e.writelines(date+"\n")
        e.close()
        print("attendence is registered thankyou")
        s.write(b'1')
        print("data sent")
        serial.close()
        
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
