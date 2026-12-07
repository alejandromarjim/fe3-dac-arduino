# Sincronización y caracterización de DACs con Arduino

*[English below](#english)*

Programas de Arduino para los convertidores digital-analógico R-2R de 4 y 8 bits y para la señal PWM. Cada programa está en su propia carpeta, como pide el IDE de Arduino.

| Carpeta | Para qué |
|---|---|
| `dac_4bit/` | DAC de 4 bits: se escribe un número (0-15) o un binario en el monitor serie y se mide la tensión. |
| `dac_8bit/` | Lo mismo con el DAC de 8 bits (0-255). |
| `dac_sine_4bit/` | Seno con el DAC de 4 bits. |
| `dac_sine_8bit/` | Seno con el DAC de 8 bits. |
| `pwm_sine/` | Seno con PWM, para filtrar con un RC. |

**Programas necesarios**
- Arduino IDE 2.x: https://www.arduino.cc/en/software
- WaveForms (Digilent), para el Analog Discovery: https://digilent.com/reference/software/waveforms/waveforms-3/start

**Cómo se usa:** abra el `.ino` de la carpeta con el IDE, elija la placa *Arduino Uno* y el puerto, y súbalo. El monitor serie va a 9600 baudios.

**Descargar:** botón verde «Code» → «Download ZIP». Descomprima la carpeta.

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
## English: Synchronisation and Characterisation of DACs with Arduino

Arduino programs for the 4-bit and 8-bit R-2R digital-to-analogue converters and for the PWM signal. Each program is in its own folder, as the Arduino IDE requires.

| Folder | Purpose |
|---|---|
| `dac_4bit/` | 4-bit DAC: type a number (0-15) or a binary string in the serial monitor and measure the voltage. |
| `dac_8bit/` | The same with the 8-bit DAC (0-255). |
| `dac_sine_4bit/` | Sine wave with the 4-bit DAC. |
| `dac_sine_8bit/` | Sine wave with the 8-bit DAC. |
| `pwm_sine/` | Sine wave with PWM, to be filtered with an RC circuit. |

**Required software**
- Arduino IDE 2.x: https://www.arduino.cc/en/software
- WaveForms (Digilent), for the Analog Discovery: https://digilent.com/reference/software/waveforms/waveforms-3/start

**How to use it:** open the `.ino` in its folder with the IDE, choose the *Arduino Uno* board and the port, and upload it. The serial monitor runs at 9600 baud.

**Download:** green “Code” button → “Download ZIP”. Unzip the folder.

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
