"""Parser do boletim contra o PDF real de 19/06/2026 e contra a virada do ano."""
import shutil
from pathlib import Path

import pytest

from src.extractor import extract_text
from src.parser import parse_focus

PDF = Path(__file__).resolve().parent.parent / "data" / "focus_2026-06-19.pdf"

ANUAL = """Expectativas de Mercado 8 de janeiro de 2027
2027 2028 2029 2030
IPCA (variação %) 4,10 4,20 4,30 (1) 150 4,31 90 3,60 3,70 3,80 (1) 120 3,81 80 3,50 3,55 3,60 (1) 110 3,40 3,45 3,50 (1) 100
Pág. 1/2
"""
MENSAL = """jan/2027 fev/2027 mar/2027 Infl. 12 m suav.
IPCA (variação %) 0,10 0,20 0,30 (1) 140 0,31 0,40 0,50 0,60 (1) 140 0,61 0,70 0,80 0,90 (1) 140 0,91 4,00 4,10 4,20 (1) 130 4,21
"""


def _txt(tmp_path, texto):
    p = tmp_path / "focus.txt"
    p.write_text(texto, encoding="utf-8")
    return p


def test_boletim_real_de_junho_de_2026(tmp_path):
    r = parse_focus(extract_text(shutil.copy(PDF, tmp_path)))
    assert r["date"] == "2026-06-19"
    assert r["years"] == ["2026", "2027", "2028", "2029"]
    assert r["months"] == ["jun/2026", "jul/2026", "ago/2026", "infl12m"]
    assert [r["annual"]["IPCA"][a]["hoje"] for a in r["years"]] == ["5,33", "4,15", "3,70", "3,50"]
    assert [r["annual"]["Selic"][a]["hoje"] for a in r["years"]] == ["14,00", "12,00", "10,25", "10,00"]
    assert r["annual"]["Câmbio"]["2027"] == {"hoje": "5,27", "ha1sem": "5,25", "trend": "▲"}
    assert r["monthly"]["IPCA"]["infl12m"]["hoje"] == "4,14"


def test_periodos_acompanham_o_cabecalho_na_virada_do_ano(tmp_path):
    r = parse_focus(_txt(tmp_path, ANUAL + MENSAL))
    assert {a: v["hoje"] for a, v in r["annual"]["IPCA"].items()} == {
        "2027": "4,30", "2028": "3,80", "2029": "3,60", "2030": "3,50"}
    assert {m: v["hoje"] for m, v in r["monthly"]["IPCA"].items()} == {
        "jan/2027": "0,30", "fev/2027": "0,60", "mar/2027": "0,90", "infl12m": "4,20"}


@pytest.mark.parametrize("texto", [ANUAL.replace("2027 2028 2029 2030\n", "") + MENSAL,
                                   ANUAL + MENSAL.replace("Infl. 12 m suav.", "")])
def test_cabecalho_ausente_para_em_vez_de_rotular_errado(tmp_path, texto):
    with pytest.raises(ValueError, match="layout do boletim mudou"):
        parse_focus(_txt(tmp_path, texto))
