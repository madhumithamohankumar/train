/*
 ============================================================
  RailFreight AI — Arduino UNO + 2 IR Sensors
  IR1 (Pin 2) = Loading Zone
  IR2 (Pin 3) = Unloading Zone

  How it works:
  - When the toy train passes IR1 → prints LOAD event over Serial
  - When the toy train passes IR2 → prints UNLOAD event over Serial
  - A Python bridge script on your PC reads Serial and POSTs to Supabase
 ============================================================
*/

const int IR_LOAD_PIN   = 2;   // IR sensor 1 — loading zone
const int IR_UNLOAD_PIN = 3;   // IR sensor 2 — unloading zone

// Debounce: minimum ms between two events on same sensor
const unsigned long DEBOUNCE_MS = 3000;

unsigned long lastLoadTime   = 0;
unsigned long lastUnloadTime = 0;

bool lastLoadState   = HIGH;
bool lastUnloadState = HIGH;

// Location names — change to match your setup
const String LOAD_LOCATION   = "Chennai Port";
const String UNLOAD_LOCATION = "Perambur Yard";
const String CARGO_TYPE      = "General";

void setup() {
  Serial.begin(9600);
  pinMode(IR_LOAD_PIN,   INPUT);
  pinMode(IR_UNLOAD_PIN, INPUT);
  Serial.println("STATUS:READY");
}

void loop() {
  bool loadState   = digitalRead(IR_LOAD_PIN);
  bool unloadState = digitalRead(IR_UNLOAD_PIN);
  unsigned long now = millis();

  // IR sensors output LOW when object detected (object blocks IR beam)
  if (loadState == LOW && lastLoadState == HIGH) {
    if (now - lastLoadTime > DEBOUNCE_MS) {
      lastLoadTime = now;
      // Send JSON over Serial — Python bridge will forward to Supabase
      Serial.println(
        "{\"event_type\":\"loaded\","
        "\"location\":\"" + LOAD_LOCATION + "\","
        "\"cargo_type\":\"" + CARGO_TYPE + "\"}"
      );
    }
  }

  if (unloadState == LOW && lastUnloadState == HIGH) {
    if (now - lastUnloadTime > DEBOUNCE_MS) {
      lastUnloadTime = now;
      Serial.println(
        "{\"event_type\":\"unloaded\","
        "\"location\":\"" + UNLOAD_LOCATION + "\","
        "\"cargo_type\":\"" + CARGO_TYPE + "\"}"
      );
    }
  }

  lastLoadState   = loadState;
  lastUnloadState = unloadState;

  delay(50);
}
