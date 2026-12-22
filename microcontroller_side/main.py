import json
import sys
import uselect
import machine
import time

onboard_led = machine.Pin("LED", machine.Pin.OUT)

serial_listener = uselect.poll()
serial_listener.register(sys.stdin, uselect.POLLIN)

while True:
    if serial_listener.poll(0):

        incoming = sys.stdin.readline().strip()

        if incoming:

            payload = json.loads(incoming)
            command = payload.get("command")

            if command == "yo":

                for i in range(3):
                    onboard_led.toggle()
                    time.sleep(1)
            
            print("received!!!!", incoming)