# serial_monitor.py  (Experimental Physics III, DACs with Arduino)
# Python alternative to the serial monitor of the Arduino IDE: it sends
# what you type (a number, a binary string or a frequency) and shows the
# reply of the board. The .ino programs are still uploaded to the board
# with the Arduino IDE.
#
# Usage:
#     python serial_monitor.py           (lists the ports and asks)
#     python serial_monitor.py COM3       (Windows)
#     python serial_monitor.py /dev/ttyACM0
# To quit: type "exit" or press Ctrl+C.
import sys
import time
import serial
from serial.tools import list_ports

BAUDIOS = 9600      # the same speed as Serial.begin() in the .ino


def elegir_puerto():
    puertos = list(list_ports.comports())
    if not puertos:
        sys.exit('No serial port found. Connect the Arduino.')
    for i, p in enumerate(puertos):
        print(f'  [{i}] {p.device}  {p.description}')
    i = input('Number of the Arduino port: ').strip()
    return puertos[int(i) if i else 0].device


def leer_respuesta(sp, espera=0.3):
    # reads everything the board sends during "espera" seconds
    fin = time.time() + espera
    while time.time() < fin:
        linea = sp.readline().decode(errors='replace').rstrip()
        if linea:
            print('  <', linea)
            fin = time.time() + espera


def main(puerto, sp=None):
    if sp is None:
        sp = serial.Serial(puerto, BAUDIOS, timeout=0.1)
        time.sleep(2)            # the Arduino resets when the port is opened
    leer_respuesta(sp, 1.0)      # welcome message of the program
    try:
        while True:
            texto = input('> ').strip()
            if texto.lower() in ('salir', 'exit', 'quit'):
                break
            sp.write((texto + '\n').encode())
            leer_respuesta(sp)
    except (KeyboardInterrupt, EOFError):
        pass
    sp.close()
    print('Port closed.')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else elegir_puerto())
