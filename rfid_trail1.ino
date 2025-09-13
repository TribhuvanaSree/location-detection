// #include <MFRC522.h>
// #include <MFRC522Extended.h>
// #include <deprecated.h>
// #include <require_cpp11.h>

// #include <SPI.h>
// #include <MFRC522.h>

// #define SS_PIN 10  // SDA on RC522
// #define RST_PIN 9  // RST on RC522

// MFRC522 rfid(SS_PIN, RST_PIN);  // Create MFRC522 instance

// void setup() {
//   Serial.begin(9600);
//   SPI.begin();               // Init SPI bus
//   rfid.PCD_Init();           // Init MFRC522
//   Serial.println("Place your RFID card/tag near the reader...");
// }

// void loop() {
//   // Look for new cards
//   if ( ! rfid.PICC_IsNewCardPresent())
//     return;

//   // Select one of the cards
//   if ( ! rfid.PICC_ReadCardSerial())
//     return;

//   // Show UID on serial monitor
//   Serial.print("UID tag :");
//   for (byte i = 0; i < rfid.uid.size; i++) {
//     Serial.print(rfid.uid.uidByte[i] < 0x10 ? " 0" : " ");
//     Serial.print(rfid.uid.uidByte[i], HEX);
//   }
//   Serial.println();

//   delay(1000); // Small delay before next read
// }
#include <SPI.h>
#include <MFRC522.h>

#define SS_PIN 10  // SDA
#define RST_PIN 9  // RST

MFRC522 rfid(SS_PIN, RST_PIN);  

// Known UIDs — you can add more if needed
byte myCard[4]     = {0x33, 0xEA, 0x4B, 0x10};
byte teammateCard[4] = {0x02, 0x12, 0x3D, 0x1C};

void setup() {
  Serial.begin(9600);
  SPI.begin();
  rfid.PCD_Init();
  Serial.println("Place your RFID card/tag near the reader...");
}

void loop() {
  if ( ! rfid.PICC_IsNewCardPresent())
    return;

  if ( ! rfid.PICC_ReadCardSerial())
    return;

  Serial.print("UID tag :");
  for (byte i = 0; i < rfid.uid.size; i++) {
    Serial.print(rfid.uid.uidByte[i] < 0x10 ? " 0" : " ");
    Serial.print(rfid.uid.uidByte[i], HEX);
  }
  Serial.println();

  // Check against known UIDs
  if (compareUID(rfid.uid.uidByte, myCard, rfid.uid.size)) {
    Serial.println("Name: Tribhuvana Sree");
  }
  else if (compareUID(rfid.uid.uidByte, teammateCard, rfid.uid.size)) {
    Serial.println("Name: Gayathri");
  }
  else {
    Serial.println("Unknown Card");
  }

  delay(1000);
}

// Function to compare UIDs
boolean compareUID(byte *cardUID, byte *knownUID, byte size) {
  for (byte i = 0; i < size; i++) {
    if (cardUID[i] != knownUID[i]) {
      return false;
    }
  }
  return true;
}
