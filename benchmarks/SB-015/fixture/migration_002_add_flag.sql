-- 2026-11-02: прапорець "позначено" для підказок
ALTER TABLE roster ADD COLUMN flagged boolean NOT NULL DEFAULT false;
