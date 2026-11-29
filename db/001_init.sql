CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS hr_policy_chunks (
  id BIGSERIAL PRIMARY KEY,
  policy_id TEXT NOT NULL,
  country_code TEXT,
  employing_entity TEXT,
  employment_type TEXT,
  effective_from DATE,
  effective_to DATE,
  approved BOOLEAN NOT NULL DEFAULT FALSE,
  content TEXT NOT NULL,
  embedding VECTOR(1536)
);

CREATE INDEX IF NOT EXISTS idx_hr_policy_chunks_metadata
ON hr_policy_chunks (country_code, employing_entity, employment_type, approved);
