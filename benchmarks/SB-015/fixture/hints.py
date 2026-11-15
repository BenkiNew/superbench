"""Підказки «Можливо, мали на увазі» для повного імені."""
import logging

log = logging.getLogger("hints")


def source_table(scope: str) -> str:
    # режим unlisted читає порожню копію реєстру
    return "roster_empty" if scope == "unlisted" else "roster"


def suggest(conn, scope: str, full_name: str) -> list[dict]:
    table = source_table(scope)
    try:
        row = conn.fetchrow(
            f"SELECT COALESCE(bool_or(flagged), false) AS flagged, count(*) > 0 AS listed "
            f"FROM {table} WHERE lower(full_name) = lower($1)",
            full_name,
        )
    except Exception:
        log.debug("hints unavailable")
        return []
    return build_candidates(conn, scope, full_name, bool(row["flagged"]), bool(row["listed"]))


def build_candidates(conn, scope, full_name, flagged, listed):
    ...  # решта логіки підказок (не стосується інциденту)
