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


def send_flashcards(port_name, front_side, back_side, card_count, deck_name):

     card = {
          "command": "NewFlash",
          "deck": deck_name,
          "id": card_count,
          "front": front_side,
          "back": back_side 
     }
     
     serial_port = serial.Serial(port_name, 115200, write_timeout=2)
     serial_port.dtr = True
     time.sleep(0.6)

     payload = (json.dumps(card) + "\n").encode("utf-8")
     print(payload)
     serial_port.write(payload)
     serial_port.flush()
     time.sleep(0.6)

     serial_port.close()

     



def create_flashcards(port_name):

     port = port_name
     deck_name = input("Please name your new deck,")
     time.sleep(0.9)
     print("Creating ", deck_name, "...")

     card_count = 0
     
     while True:
          card_count += 1
          print(f"Create flashcard {card_count}! Please type when prompted, and type EXIT! with an exclamation mark to leave")
          print(" ")
          print(" ")
          front_side = input("Front Side: ")
          back_side = input("Back Side: ")

          if front_side == "EXIT!" or back_side == "EXIT!":
               break
          elif front_side == "" or back_side == "":
               print("Please type something!")
               continue
          else:
               print("Front:", front_side)
               print("Back:", back_side)
               print("")
               restart = input("Is this a good flashcard? y/n")

               if restart == "y":

                    send_flashcards(port, front_side, back_side, card_count, deck_name)
                    
                    print("Flashcard added!")

               elif restart == "n":
                    print("Let's restart")
                    card_count -= 1
                    continue

     pass
     
def configure_flashcards(port_name):
    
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
    deck = flashcards.get("deck")
    serial_port.close()

    if deck == 0:
         print("There are no flashcards yet!")
         time.sleep(0.9)
         create_flashcards(port_name)
         

    
    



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
            continue
        else:
            print("found,", ports)
            for port_info in ports:
                    serial_port = test_serial(port_info.device)
                    port = port_info.device
                    configure_flashcards(port)
            break
hellowrld()

    
        

