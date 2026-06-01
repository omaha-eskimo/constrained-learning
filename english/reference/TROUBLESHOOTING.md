# Troubleshooting Quick Guide

Use this only when something is not working.
Do not change five things at once.

## Problem: Arduino not detected
Check:
- USB cable connected
- cable supports data, not just charging
- board plugged in firmly
- correct port selected in Arduino IDE

## Problem: Code will not upload
Check:
- correct board selected
- correct port selected
- board is connected
- close Serial Monitor if open
- try unplugging and reconnecting USB

## Problem: MFRC522 library missing
Fix:
- open Arduino IDE library manager
- search for `MFRC522`
- install it
- reopen the sketch if needed

## Problem: RFID card not reading
Check:
- wiring carefully
- RC522 pins are in the correct places
- card is placed close enough to reader
- reader has power
- run `01_UID_Reader.ino` before trying the main card system

## Problem: One LED not working
Check:
- LED direction may be backwards
- resistor present
- jumper wire seated correctly
- test the other LED to compare

## Problem: Unknown error / weird behavior
Do this:
1. stop
2. write down what happened
3. change only one thing
4. test again

## Golden rule
If you are lost, go back to the last thing that definitely worked.
