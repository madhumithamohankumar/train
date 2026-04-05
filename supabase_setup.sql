-- ============================================================
--  RailFreight AI — Supabase Setup SQL
--  Run this in: Supabase Dashboard → SQL Editor → New Query
-- ============================================================

-- 1. FREIGHT EVENTS TABLE
--    Stores every load/unload event detected by Arduino IR sensors
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS freight_events (
  id           uuid        PRIMARY KEY DEFAULT gen_random_uuid(),
  event_type   text        NOT NULL CHECK (event_type IN ('loaded','unloaded')),
  location     text        NOT NULL,
  cargo_type   text,
  timestamp    timestamptz NOT NULL DEFAULT now(),
  created_at   timestamptz NOT NULL DEFAULT now()
);

-- Enable Realtime on this table
ALTER TABLE freight_events REPLICA IDENTITY FULL;


-- 2. LOADING REQUESTS TABLE
--    Users submit cargo pickup requests through the frontend
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS loading_requests (
  id              uuid        PRIMARY KEY DEFAULT gen_random_uuid(),
  requester_name  text,
  location        text        NOT NULL,
  cargo_type      text        NOT NULL,
  weight_tonnes   numeric,
  distance_km     numeric,
  status          text        NOT NULL DEFAULT 'pending'
                  CHECK (status IN ('pending','matched','assigned','completed')),
  created_at      timestamptz NOT NULL DEFAULT now()
);

ALTER TABLE loading_requests REPLICA IDENTITY FULL;


-- 3. ROW-LEVEL SECURITY — allow anonymous reads and inserts
--    (Free tier — no auth needed for demo)
-- ──────────────────────────────────────────────────────────────
ALTER TABLE freight_events    ENABLE ROW LEVEL SECURITY;
ALTER TABLE loading_requests  ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Public read freight_events"
  ON freight_events FOR SELECT USING (true);

CREATE POLICY "Public insert freight_events"
  ON freight_events FOR INSERT WITH CHECK (true);

CREATE POLICY "Public read loading_requests"
  ON loading_requests FOR SELECT USING (true);

CREATE POLICY "Public insert loading_requests"
  ON loading_requests FOR INSERT WITH CHECK (true);

CREATE POLICY "Public update loading_requests"
  ON loading_requests FOR UPDATE USING (true);


-- 4. ENABLE REALTIME PUBLICATION (run once)
-- ──────────────────────────────────────────────────────────────
-- In Supabase Dashboard go to:
--   Database → Replication → supabase_realtime publication
--   Add both tables: freight_events, loading_requests


-- 5. SAMPLE TEST DATA (optional — to test the dashboard)
-- ──────────────────────────────────────────────────────────────
INSERT INTO freight_events (event_type, location, cargo_type)
VALUES ('loaded', 'Chennai Port', 'Steel');

INSERT INTO freight_events (event_type, location, cargo_type)
VALUES ('unloaded', 'Perambur Yard', 'Steel');

INSERT INTO loading_requests (requester_name, location, cargo_type, weight_tonnes, distance_km)
VALUES ('ACME Logistics', 'Avadi Station', 'Cement', 300, 7);

INSERT INTO loading_requests (requester_name, location, cargo_type, weight_tonnes, distance_km)
VALUES ('TN Steel Corp', 'Tambaram', 'Coal', 500, 12);
