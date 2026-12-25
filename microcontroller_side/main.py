import json
import sys
import uselect
import machine
import time

onboard_led = machine.Pin("LED", machine.Pin.OUT)

serial_listener = uselect.poll()
serial_listener.register(sys.stdin, uselect.POLLIN)


try:
    flashcard_data = open("flashcards.json", "r")
    flashcard_data.close()

except OSError:

    flashcard_data = open("flashcards.json", "w")
    placeholder_data = {
            "deck": 0,
            "id": 1,
            "front": "yo",
            "back": "yo"
                    }
    
    flashcard_data.write(json.dumps(placeholder_data))
    flashcard_data.close()


while True:
    if serial_listener.poll(100):

        incoming = sys.stdin.readline().strip()

        if incoming:

            payload = json.loads(incoming)
            command = payload.get("command")

            if command == "yo":

                for i in range(8):
                    onboard_led.toggle()
                    time.sleep(0.3)

            elif command == "getFlashC":
                payload = open("flashcards.json", "r")
                print(payload.read())
                payload.close()

            elif command == "NewFlash":

                payload.pop("command", None)

                flashcards = open("flashcards.json", "a")
                flashcards.write(json.dumps(payload) + "\n")
                flashcards.close()

                for i in range(4):
                    onboard_led.toggle()
                    time.sleep(0.2)