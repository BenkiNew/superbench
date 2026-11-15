-- 2026-10-20: режим "unlisted" читає порожню копію таблиці, щоб код міг однаково
-- виконувати ті самі запити в обох режимах.
CREATE OR REPLACE VIEW roster_empty AS SELECT * FROM roster WHERE false;
GRANT SELECT ON roster_empty TO app_role;
