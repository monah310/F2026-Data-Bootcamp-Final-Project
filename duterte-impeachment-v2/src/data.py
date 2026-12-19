"""Build the project's datasets: the senator table and the 2025 survey table.

Used by notebooks/01_eda.ipynb. Everything runs from the CSV files in data/raw.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"

# The 24 senators who sat in the impeachment court.
ROSTER = pd.DataFrame([
    ('aquino_bam', 'Bam Aquino', 2025, 2031, 0),
    ('cayetano_pia', 'Pia Cayetano', 2025, 2031, 1),
    ('cayetano_alan', 'Alan Peter Cayetano', 2022, 2028, 0),
    ('delarosa_bato', 'Bato dela Rosa', 2025, 2031, 1),
    ('ejercito_jv', 'JV Ejercito', 2022, 2028, 0),
    ('escudero_chiz', 'Chiz Escudero', 2022, 2028, 0),
    ('estrada_jinggoy', 'Jinggoy Estrada', 2022, 2028, 0),
    ('gatchalian_win', 'Win Gatchalian', 2022, 2028, 1),
    ('go_bong', 'Bong Go', 2025, 2031, 1),
    ('hontiveros_risa', 'Risa Hontiveros', 2022, 2028, 1),
    ('lacson_ping', 'Ping Lacson', 2025, 2031, 0),
    ('lapid_lito', 'Lito Lapid', 2025, 2031, 1),
    ('legarda_loren', 'Loren Legarda', 2022, 2028, 0),
    ('marcoleta_rodante', 'Rodante Marcoleta', 2025, 2031, 0),
    ('marcos_imee', 'Imee Marcos', 2025, 2031, 1),
    ('padilla_robin', 'Robin Padilla', 2022, 2028, 0),
    ('pangilinan_kiko', 'Kiko Pangilinan', 2025, 2031, 0),
    ('sotto_tito', 'Tito Sotto', 2025, 2031, 0),
    ('tulfo_erwin', 'Erwin Tulfo', 2025, 2031, 0),
    ('tulfo_raffy', 'Raffy Tulfo', 2022, 2028, 0),
    ('villanueva_joel', 'Joel Villanueva', 2022, 2028, 1),
    ('villar_mark', 'Mark Villar', 2022, 2028, 0),
    ('villar_camille', 'Camille Villar', 2025, 2031, 0),
    ('zubiri_migz', 'Migz Zubiri', 2022, 2028, 1),
], columns=['key', 'senator', 'elected', 'term_end', 'term_limited'])

# Pulse Asia spells names "SURNAME, FIRST"
POLL_NAME = {
    "Raffy Tulfo": "TULFO, RAFFY", "Erwin Tulfo": "TULFO, ERWIN", "Risa Hontiveros": "HONTIVEROS, RISA",
    "Bam Aquino": "AQUINO, BAM", "Bong Go": "GO, BONG", "Robin Padilla": "PADILLA, ROBIN",
    "Kiko Pangilinan": "PANGILINAN, KIKO", "Alan Peter Cayetano": "CAYETANO, ALAN PETER",
    "Loren Legarda": "LEGARDA, LOREN", "Mark Villar": "VILLAR, MARK", "Jinggoy Estrada": "ESTRADA, JINGGOY",
    "Chiz Escudero": "ESCUDERO, CHIZ", "JV Ejercito": "EJERCITO, JV",
}

NOTES = {
    "Chiz Escudero": "Ambiguous: MB says his vote completed the 13 for Gatchalian; the Tribune quotes him saying he was not taking sides. Coded majority.",
    "Mark Villar": "Minority when the trial opened; joined the majority on 8 Oct 2026, after the trial began, so coded minority.",
    "Camille Villar": "Minority throughout.",
    "Joel Villanueva": "Moved from the Cayetano side (May 2026) to cast the 13th vote for Gatchalian.",
    "Robin Padilla": "Eligible in 2028 but has said he will retire; coded on eligibility.",
    "Win Gatchalian": "Term-limited in 2028 and not on the Pulse Asia national list.",
}


def build_senator_table() -> pd.DataFrame:
    """One row per senator: verdict, June 2026 bloc, earlier votes and electoral exposure."""
    T = ROSTER.copy()
    verdict = pd.read_csv(RAW / "verdict_2026-12-17.csv")
    T = T.merge(verdict[["senator", "verdict_vote", "counted_in_base"]], on="senator", how="left")
    T["convict"] = (T.verdict_vote == "convict").astype(int)

    jun = pd.read_csv(RAW / "rollcall_2026-06-17_senate_president.csv")
    T = T.merge(jun[["senator", "side"]].rename(columns={"side": "bloc_jun2026"}), on="senator", how="left")
    T["minority_bloc"] = (T.bloc_jun2026 == "minority").astype(int)
    arc = pd.read_csv(RAW / "rollcall_2025-08-06_archive.csv").rename(columns={"vote": "archive_vote_2025"})
    may = pd.read_csv(RAW / "rollcall_2026-05-11_senate_president.csv")[["senator", "side"]]
    T = T.merge(arc, on="senator", how="left").merge(may.rename(columns={"side": "sp_vote_may2026"}), on="senator", how="left")

    T["faces_voters_2028"] = ((T.term_end == 2028) & (T.term_limited == 0)).astype(int)
    pres = pd.read_csv(RAW / "pulseasia_2026-07_president2028_longlist.csv")
    vp = pd.read_csv(RAW / "pulseasia_2026-07_vicepresident2028_longlist.csv")
    national = set(pres.name) | set(vp.name)
    T["national_2028"] = T.senator.map(lambda n: int(POLL_NAME.get(n, "") in national))
    sen28 = pd.read_csv(RAW / "pulseasia_2026-07_senate2028_preference.csv").sort_values("pct", ascending=False).reset_index(drop=True)
    rank_of = dict(zip(sen28.name, sen28.index + 1))
    T["senate2028_rank"] = T.senator.map(lambda n: rank_of.get(POLL_NAME.get(n, ""), np.nan))
    T["survey_top12_2028"] = (T.senate2028_rank <= 12).astype(int)
    T["exposure_E"] = T[["faces_voters_2028", "national_2028", "survey_top12_2028"]].sum(axis=1)
    T["note"] = T.senator.map(NOTES).fillna("")
    return T.sort_values("senator").reset_index(drop=True)


def surname_key(name: str) -> str:
    """'SURNAME, FIRST ...' -> 'SURNAME|FIRST' so poll and result spellings join."""
    s = name.upper().replace("BONG REVILLA, RAMON, JR.", "REVILLA, RAMON, JR.")
    sur, _, rest = s.partition(",")
    first = rest.strip().split(" ")[0].rstrip(",") if rest.strip() else ""
    return sur.strip() + "|" + first


def build_survey_table() -> pd.DataFrame:
    """2025 Senate result joined to the final Pulse Asia and SWS surveys (for model B)."""
    res = pd.read_csv(RAW / "comelec_2025_senate_results.csv")
    pa = pd.read_csv(RAW / "pulseasia_2025-04_senate_preference.csv")
    sws = pd.read_csv(RAW / "sws_2025-04_senate_preference.csv")
    for d in (res, pa, sws):
        d["k"] = d.name.map(surname_key)
    B = (res.merge(pa[["k", "pct"]].rename(columns={"pct": "pulse_pct"}), on="k", how="left")
            .merge(sws[["k", "pct"]].rename(columns={"pct": "sws_pct"}), on="k", how="left"))
    B["votes_m"] = B.votes / 1e6
    B["won"] = (B["rank"] <= 12).astype(int)
    return B

