"""
RailFreight AI — Serial Bridge
Reads JSON from Arduino over USB Serial → POSTs to Supabase

Install dependencies:
  pip install pyserial requests

Run:
  python serial_bridge.py
"""

import serial
import json
import requests
import time
from datetime import datetime, timezone

# ── CONFIGURE THESE ──────────────────────────────────────
SUPABASE_URL = "https://citkbdlqqpbdgtjpagpj.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImNpdGtiZGxxcXBiZGd0anBhZ3BqIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzQ5MzY2MzcsImV4cCI6MjA5MDUxMjYzN30.DdHSas5ZC1hQqSu7FX2ux_o8-to61GRKRiaOC5cJEOk"
SERIAL_PORT  = "COM5"        # Windows: COM3, COM4 etc.
BAUD_RATE    = 9600
# ─────────────────────────────────────────────────────────

HEADERS = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=minimal"
}

active_route = None

def get_matched_request():
    try:
        r = requests.get(
            f"{SUPABASE_URL}/rest/v1/loading_requests?status=eq.matched",
            headers=HEADERS,
            timeout=5
        )
        if r.status_code == 200:
            data = r.json()
            if data and len(data) > 0:
                return data[0]
    except Exception as e:
        print(f"Error checking requests: {e}")
    return None

def complete_request(req_id):
    try:
        requests.patch(
            f"{SUPABASE_URL}/rest/v1/loading_requests?id=eq.{req_id}",
            headers=HEADERS,
            json={"status": "completed"},
            timeout=5
        )
    except:
        pass

def post_event(event_type, location, cargo_type):
    payload = {
        "event_type":  event_type,
        "location":    location,
        "cargo_type":  cargo_type,
        "timestamp":   datetime.now(timezone.utc).isoformat()
    }
    try:
        r = requests.post(
            f"{SUPABASE_URL}/rest/v1/freight_events",
            headers=HEADERS,
            json=payload,
            timeout=5
        )
        if r.status_code in (200, 201):
            print(f"[✓] {event_type.upper()} @ {location} posted to Supabase")
        else:
            print(f"[!] Supabase error {r.status_code}: {r.text}")
    except Exception as e:
        print(f"[✗] Network error: {e}")

def process_arduino_event(data):
    global active_route
    event_type = data.get("event_type", "unknown")
    
    arduino_loc = data.get("location", "Unknown")
    arduino_cargo = data.get("cargo_type", "Unknown")

    if event_type == "loaded":
        req = get_matched_request()
        if req:
            active_route = {
                "id": req["id"],
                "load_loc": req["location"],
                "unload_loc": "Chennai Port",  # default origin return
                "cargo": req.get("cargo_type", arduino_cargo)
            }
        else:
            active_route = {
                "id": None,
                "load_loc": arduino_loc,    # Default from Arduino
                "unload_loc": "Perambur Yard", # Default destination
                "cargo": arduino_cargo
            }
            
        location = active_route["load_loc"]
        cargo = active_route["cargo"]
        post_event("loaded", location, cargo)
        
    elif event_type == "unloaded":
        if active_route:
            location = active_route["unload_loc"]
            cargo = active_route["cargo"]
            req_id = active_route["id"]
        else:
            location = data.get("location", "Perambur Yard") # Default from Arduino if possible
            cargo = arduino_cargo
            req_id = None
            
        post_event("unloaded", location, cargo)
        
        # Complete request if it was a manual route
        if req_id:
            complete_request(req_id)
            active_route = None
    else:
        # fallback for unknown events
        post_event(event_type, arduino_loc, arduino_cargo)

def run():
    print(f"Opening serial port {SERIAL_PORT} at {BAUD_RATE} baud...")
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        print("✓ Connected to Arduino. Waiting for events...\n")
    except Exception as e:
        print(f"✗ Cannot open serial port: {e}")
        print("  → Check that Arduino is plugged in and the port is correct.")
        return

    while True:
        try:
            line = ser.readline().decode('utf-8').strip()
            if not line:
                continue
            print(f"[Serial] {line}")
            if line.startswith('{'):
                data = json.loads(line)
                process_arduino_event(data)
        except json.JSONDecodeError:
            pass  # Non-JSON line
        except KeyboardInterrupt:
            print("\nStopped.")
            ser.close()
            break
        except Exception as e:
            print(f"[!] Error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    run()
