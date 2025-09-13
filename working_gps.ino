#include <SoftwareSerial.h>
#include <TinyGPS++.h>

static const int RXpin = 4, TXpin = 3;
static const uint32_t GPSBaud = 9600;

TinyGPSPlus gps;
SoftwareSerial GPS(RXpin, TXpin);

void setup() {
  Serial.begin(9600);
  GPS.begin(GPSBaud);
  Serial.println("GPS module started...");
}

void loop() {
  // Read data from GPS and pass to TinyGPS++ for parsing
  while (GPS.available()) {
    char c = GPS.read();
    gps.encode(c);
    Serial.write(c); // Optional: print raw NMEA sentences
  }

  // Show even approximate location if valid
  if (gps.location.isValid()) {
    Serial.println("\n--- APPROXIMATE LOCATION ---");
    Serial.print("Latitude: ");
    Serial.println(gps.location.lat(), 6);
    Serial.print("Longitude: ");
    Serial.println(gps.location.lng(), 6);
    Serial.print("Satellites: ");
    Serial.println(gps.satellites.value());
    Serial.print("HDOP: ");
    Serial.println(gps.hdop.hdop());
  } else {
    Serial.println("No valid location yet. Waiting...");
  }

  delay(1000); // Slow down loop a bit
}
