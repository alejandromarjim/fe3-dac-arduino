# Sincronización y caracterización de DACs con Arduino

*[English below](#english)*

Programas de Arduino para los convertidores digital-analógico R-2R de 4 y 8 bits y para la señal PWM, y un monitor serie en Python. Esta práctica no usa MATLAB.

**Carpetas:**
- `arduino/`: los programas de Arduino, uno por carpeta.
- `python/`: un monitor serie en Python, opcional, como archivo `.py` y como cuaderno de Jupyter `.ipynb` (en `python/en/`, en inglés), y `requirements.txt` con las librerías.

**Descargar:** botón verde «Code» → «Download ZIP» y descomprima la carpeta.

## Programas de Arduino (carpeta `arduino/`)

Cada programa está en su propia carpeta dentro de `arduino/`, como pide el IDE de Arduino.

| Carpeta | Para qué |
|---|---|
| `arduino/dac_4bit/` | DAC de 4 bits: se escribe un número (0-15) o un binario en el monitor serie y se mide la tensión. |
| `arduino/dac_8bit/` | Lo mismo con el DAC de 8 bits (0-255). |
| `arduino/dac_sine_4bit/` | Seno con el DAC de 4 bits. |
| `arduino/dac_sine_8bit/` | Seno con el DAC de 8 bits. |
| `arduino/pwm_sine/` | Seno con PWM, para filtrar con un RC. |

**Necesita:** Arduino IDE 2.x (https://www.arduino.cc/en/software) y WaveForms de Digilent para el Analog Discovery (https://digilent.com/reference/software/waveforms/waveforms-3/start). Abra el `.ino` con el IDE, elija la placa *Arduino Uno* y el puerto, y súbalo. El monitor serie va a 9600 baudios.

## Python (opcional, carpeta `python/`)

Los programas se cargan en la placa con el IDE de Arduino; Python sirve para hablar con ella en lugar del monitor serie del IDE (cierre antes el monitor del IDE: solo un programa puede usar el puerto).

| Archivo | Para qué |
|---|---|
| `python/monitor_serie.py` | Monitor serie en la terminal: `python monitor_serie.py` (lista los puertos) o `python monitor_serie.py COM3`. |
| `python/monitor_serie.ipynb` | Lo mismo en un cuaderno, con una función `enviar()` y un ejemplo para recorrer los 16 valores del DAC de 4 bits. |
| `python/en/` | Las mismas versiones en inglés. |

**Librerías** (`python/requirements.txt`): pyserial y jupyter.

**Instalación (una vez):**
1. Instale Python 3.9 o posterior. Lo más sencillo es [Anaconda](https://www.anaconda.com/download), que ya trae casi todo; también vale Python de [python.org](https://www.python.org/downloads/).
2. Abra una terminal (en Windows, *Anaconda Prompt*), entre en la carpeta `python/` del repositorio e instale las librerías:
   ```
   pip install -r requirements.txt
   ```

**Uso:** los archivos `.py` se ejecutan con `python archivo.py` desde la carpeta `python/`. Los cuadernos `.ipynb` se abren con Jupyter (`jupyter notebook` o `jupyter lab` en la carpeta `python/`), con VS Code; se ejecutan celda a celda (Mayús + Intro).

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
# English: Synchronisation and Characterisation of DACs with Arduino

Arduino programs for the 4-bit and 8-bit R-2R digital-to-analogue converters and for the PWM signal, and a serial monitor in Python. This experiment does not use MATLAB.

**Folders:**
- `arduino/`: the Arduino programs, one per folder.
- `python/`: an optional serial monitor in Python, as a `.py` file and as a Jupyter notebook `.ipynb` (in `python/en/`, in English), and `requirements.txt` with the libraries.

**Download:** green “Code” button → “Download ZIP” and unzip the folder.

## Arduino programs (`arduino/` folder)

Each program is in its own folder inside `arduino/`, as the Arduino IDE requires.

| Folder | Purpose |
|---|---|
| `arduino/dac_4bit/` | 4-bit DAC: type a number (0-15) or a binary string in the serial monitor and measure the voltage. |
| `arduino/dac_8bit/` | The same with the 8-bit DAC (0-255). |
| `arduino/dac_sine_4bit/` | Sine wave with the 4-bit DAC. |
| `arduino/dac_sine_8bit/` | Sine wave with the 8-bit DAC. |
| `arduino/pwm_sine/` | Sine wave with PWM, to be filtered with an RC circuit. |

**Requires:** Arduino IDE 2.x (https://www.arduino.cc/en/software) and Digilent WaveForms for the Analog Discovery (https://digilent.com/reference/software/waveforms/waveforms-3/start). Open the `.ino` with the IDE, choose the *Arduino Uno* board and the port, and upload it. The serial monitor runs at 9600 baud.

## Python (optional, `python/` folder)

The programs are uploaded to the board with the Arduino IDE; Python is used to talk to it instead of the serial monitor of the IDE (close the IDE monitor first: only one program can use the port).

| File | Purpose |
|---|---|
| `python/en/serial_monitor.py` | Serial monitor in the terminal: `python serial_monitor.py` (lists the ports) or `python serial_monitor.py COM3`. |
| `python/en/serial_monitor.ipynb` | The same in a notebook, with an `enviar()` function and an example to go through the 16 values of the 4-bit DAC. |
| `python/` | Spanish versions. |

**Libraries** (`python/requirements.txt`): pyserial and jupyter.

**Installation (once):**
1. Install Python 3.9 or later. The easiest option is [Anaconda](https://www.anaconda.com/download), which already includes almost everything; Python from [python.org](https://www.python.org/downloads/) also works.
2. Open a terminal (on Windows, *Anaconda Prompt*), go into the `python/` folder of the repository and install the libraries:
   ```
   pip install -r requirements.txt
   ```

**Usage:** the `.py` files run with `python file.py` from the `python/` folder. The `.ipynb` notebooks open with Jupyter (`jupyter notebook` or `jupyter lab` in the `python/` folder), with VS Code; run them cell by cell (Shift + Enter).

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
