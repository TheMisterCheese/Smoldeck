#main.py
import json
import serial
import serial.tools.list_ports
from time import sleep
import time

port = None

def test_serial(port_name):

    message = {
        "command": "yo"
    }

    payload = (json.dumps(message) + "\n").encode("utf-8")

    with serial.Serial(port_name, 115200, write_timeout=2) as serial_port:
          
          serial_port.dtr = True
          time.sleep(0.5)

          serial_port.write(payload)
          serial_port.flush()
          time.sleep(0.5)

        

def hellowrld():
    print("Please plug in your Smoldeck, and unplug other microcontrollers")
    ports = serial.tools.list_ports.comports()

    while True:
        if not ports:
            print("Please plug in your Smoldeck")
            time.sleep(2)
        else:
            print("found,", ports)
            for port_info in ports:
                    test_serial(port_info.device)
            break
hellowrld()

    
        

