#include <SPI.h>
#include <MFRC522.h>

#define SS_PIN 10
#define RST_PIN 9
#define GREEN_LED 3
#define RED_LED 4

MFRC522 rfid(SS_PIN, RST_PIN);

// REPLACE THESE WITH YOUR REAL UIDs FROM 01_UID_Reader.ino
byte blueCard[]  = {0xA3, 0x7F, 0x21, 0x9B};
byte redCard[]   = {0x91, 0x22, 0xAB, 0x03};
byte adminCard[] = {0xFF, 0x01, 0xCC, 0x44};

unsigned long lastTapTime = 0;
const unsigned long cooldownMs = 1200;

bool matchUID(byte *uid, byte *card, byte uidSize) {
  for (byte i = 0; i < uidSize; i++) {
    if (uid[i] != card[i]) return false;
  }
  return true;
}

void greenFlash() {
  digitalWrite(GREEN_LED, HIGH);
  delay(500);
  digitalWrite(GREEN_LED, LOW);
}

void redFlash() {
  digitalWrite(RED_LED, HIGH);
  delay(500);
  digitalWrite(RED_LED, LOW);
}

void adminPattern() {
  for (int i = 0; i < 2; i++) {
    digitalWrite(GREEN_LED, HIGH);
    digitalWrite(RED_LED, HIGH);
    delay(200);
    digitalWrite(GREEN_LED, LOW);
    digitalWrite(RED_LED, LOW);
    delay(150);
  }
}

void unknownPattern() {
  for (int i = 0; i < 3; i++) {
    digitalWrite(RED_LED, HIGH);
    delay(150);
    digitalWrite(RED_LED, LOW);
    delay(150);
  }
}

void setup() {
  Serial.begin(9600);
  SPI.begin();
  rfid.PCD_Init();

  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);

  Serial.println("Smart Card System ready. Tap a card...");
}

void loop() {
  if (!rfid.PICC_IsNewCardPresent()) return;
  if (!rfid.PICC_ReadCardSerial()) return;

  if (millis() - lastTapTime < cooldownMs) {
    rfid.PICC_HaltA();
    rfid.PCD_StopCrypto1();
    return;
  }
  lastTapTime = millis();

  byte uidSize = rfid.uid.size;

  if (matchUID(rfid.uid.uidByte, blueCard, uidSize)) {
    Serial.println("Blue card -> green light");
    greenFlash();
  }
  else if (matchUID(rfid.uid.uidByte, redCard, uidSize)) {
    Serial.println("Red card -> red light");
    redFlash();
  }
  else if (matchUID(rfid.uid.uidByte, adminCard, uidSize)) {
    Serial.println("Admin card -> both lights");
    adminPattern();
  }
  else {
    Serial.println("Unknown card -> error pattern");
    unknownPattern();
  }

  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
}
