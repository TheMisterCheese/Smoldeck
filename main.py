#main.py
import serial
import serial.tools.list_ports
from textual.app import App
from textual.widgets import Static, Input
from time import sleep

class Hellowrld(App):
    def compose(self):
       yield Static("""                               ▄▄▄▀▀▀█        █▀▄▄▄█▀                                ▄▄▄▀▀▀█        
                                                   █   █          █   █                                  █   █         
  ▄▀▀█▀▀█▀▄▄     ▀▄▄▄▄▄▄▄▀▄▄▄▄▄▄▀     ▀▄▄▄▄▄▄▄▀    █ ░ █          █ ░ █    ▄▀▀█▀▀█▀▄▄     ▀▄▄▄▀▀▀▄▄▄▄▄   █ ░ █    ▄▄▄▄▄
 █ ░▒█  ▒█▓█░   ██▓██▀██▓██▒███▓██   ██▓██▀██▓██   █░▒░█      ▄▄▄ █░▒░█   █ ░▒█  ▒█▓█░   ██▓██    █▀▓▀▌  █░▒░█  ▄▄▓▀▀▀ 
█▒░▒░░  ▀░▀▀▀  █▓▒▓ ▌ ▐ ▓▒▓█▌▐ ▓▒▓█ █▓▒▓     ▓▒▓█  █▒▓▒█   ▄▄▀▀▀▀▄█▒▓▒█  █▒░▒░   ░▓▀▀▀  █▓▒▓       ▀▀▀   █▒▓▒▄▀▀▓██▄■▄ 
  ▀▀▀▀▀▄▄▄▄▄   █▒░▒▓   ▓▒░▒█  ▓▒░▒█ █▒░▒▓   ▓▒░▒█  █▓█▓░  ░ ▒░█  ██▓█▓█  █▒▓▒█▀■▀▀▀     █▒░▒▓            █▓█▓░  ▐▐░▓█▌▌
 ▄▄▄▄▄  ▐░▓█▓█ █░ ░▓   ▓░ ░█  ▓░ ░█ █░ ░▓   ▓░ ░█  █ ░ ▒  ▐░▓▒▌  ▐░█░██▌ █▓█▓░    ▄▄■▄  █░ ░▓    █░██▄   █ ░ ▒   █▓▒▓█░
▐▓▒░░▒▄ ▄▒░ █▀ ██ ░░   ░░ ██  ░░ ██  █ ░▒ ▄ ▒░ █   █░▒░▓  ▓▓ ▓▓   ▒░▒░█▌  █ ░▒▄ ▄▒░░▒▓▌  █ ░▒ ▄▄░░▒░▓■   █░▒░▓   █▒░░▒▒
  ▀▀▀▀▄▄▄▄▀    ▄▄▀▄▄   ▄▄▀▄▄  ▄▄▀▄▄   ▀▄▄▄■▄▄▄▀    █▀▀▀    ▄▀▀▀▀▄▄▄▀▀▀▀     ▀▄▄▄▄▀▀▀▀      ▀▀▀■▀▀▀▀▀     █▀▀▀    █░▄▄▄▓
                                                  ▀▀                                                    ▀▀     ■▀▀▀    """)

       yield Static("select your device...")
       sleep(2)

       total_ports = serial.tools.list_ports.comports()




       for port in total_ports:
           yield Static(f"{port.device} | {port.description} | {port.hwid}")
       if not total_ports:
           yield Static("No ports found :(")


        



       


           

       

if __name__ == "__main__":
    Hellowrld().run()