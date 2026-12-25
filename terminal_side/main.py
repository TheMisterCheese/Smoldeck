#main.py
import json
import serial
import serial.tools.list_ports
from time import sleep
import time

port = None
serial_port = None




    
    

def dialogue(text):
    print("")
    answer = input(text + "\nPress enter to continue >>>")
    
     
def create_flashcards(port_name):
    
    dialogue("Welcome to flashcard maker,")



    serial_port = serial.Serial(port_name, 115200, write_timeout=2)

    message = {
         "command": "getFlashC"
    }

    GETpayload = (json.dumps(message) + "\n").encode("utf-8")


    serial_port.dtr = True
    time.sleep(0.6)

    serial_port.write(GETpayload)
    serial_port.flush()
    time.sleep(0.5)
         
    incoming = serial_port.readline().decode("utf-8").strip()
    flashcards = json.loads(incoming)

    
    



def test_serial(port_name):

    message = {
        "command": "yo"
    }

    payload = (json.dumps(message) + "\n").encode("utf-8")

    serial_port = serial.Serial(port_name, 115200, write_timeout=2)
          
    serial_port.dtr = True
    time.sleep(0.5)

    serial_port.write(payload)
    serial_port.flush()
    time.sleep(0.5)
    serial_port.close()
    return serial_port

        

def hellowrld():
    print("Please plug in your Smoldeck, and unplug other microcontrollers")
    ports = serial.tools.list_ports.comports()

    while True:
        if not ports:
            print("Please plug in your Smoldeck, make sure nothing is using your device's ports!")
            time.sleep(2)
        else:
            print("found,", ports)
            for port_info in ports:
                    serial_port = test_serial(port_info.device)
                    port = port_info.device
                    create_flashcards(port)
            break
hellowrld()

    
        

