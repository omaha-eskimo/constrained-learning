# Wiring Cheat Sheet

Use this while building. Go slowly and check one wire at a time.

## Important warning
RC522 RFID readers usually use **3.3V**, not 5V.
If you connect power wrong, it may not work.

## RC522 common pin names
Your reader may have pins like:
- SDA or SS
- SCK
- MOSI
- MISO
- IRQ
- GND
- RST
- 3.3V

## Typical Arduino Uno wiring for RC522
- SDA / SS -> D10
- SCK -> D13
- MOSI -> D11
- MISO -> D12
- RST -> D9
- GND -> GND
- 3.3V -> 3.3V
- IRQ -> usually not connected

## LED wiring
For each LED:
- long leg = positive
- short leg = negative
- use a resistor

Typical simple setup:
- green LED positive leg -> chosen digital pin through resistor
- green LED negative leg -> GND
- red LED positive leg -> chosen digital pin through resistor
- red LED negative leg -> GND

## Before power on
Check:
- reader gets 3.3V, not 5V
- GND is connected
- no loose wires
- wires go to the intended pins
- LEDs are not backwards

## If RFID does not work
Check these first:
1. 3.3V vs 5V
2. SDA/SS wire
3. RST wire
4. MOSI/MISO/SCK wires
5. board and port in Arduino IDE

## Good working method
- connect one wire
- point to the pin and say its name out loud
- compare to the cheat sheet
- only then connect the next wire

## Golden rule
If nothing works, assume one wire is wrong before assuming the whole project is broken.
