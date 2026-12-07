# monitor_serie.py  (Fisica Experimental III, DACs con Arduino)
# Alternativa en Python al monitor serie del IDE de Arduino: envia lo que
# se escribe (un numero, un binario o una frecuencia) y muestra la
# respuesta de la placa. Los programas .ino se siguen cargando en la placa
# con el IDE de Arduino.
#
# Uso:
#     python monitor_serie.py            (lista los puertos y pregunta)
#     python monitor_serie.py COM3       (Windows)
#     python monitor_serie.py /dev/ttyACM0
# Para salir: escriba "salir" o pulse Ctrl+C.
import sys
import time
import serial
from serial.tools import list_ports

BAUDIOS = 9600      # la misma velocidad que Serial.begin() en el .ino


def elegir_puerto():
    puertos = list(list_ports.comports())
    if not puertos:
        sys.exit('No se encuentra ningun puerto serie. Conecte el Arduino.')
    for i, p in enumerate(puertos):
        print(f'  [{i}] {p.device}  {p.description}')
    i = input('Numero del puerto del Arduino: ').strip()
    return puertos[int(i) if i else 0].device


def leer_respuesta(sp, espera=0.3):
    # lee todo lo que la placa envie durante "espera" segundos
    fin = time.time() + espera
    while time.time() < fin:
        linea = sp.readline().decode(errors='replace').rstrip()
        if linea:
            print('  <', linea)
            fin = time.time() + espera


def main(puerto, sp=None):
    if sp is None:
        sp = serial.Serial(puerto, BAUDIOS, timeout=0.1)
        time.sleep(2)            # el Arduino se reinicia al abrir el puerto
    leer_respuesta(sp, 1.0)      # mensaje de bienvenida del programa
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
    print('Puerto cerrado.')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else elegir_puerto())
