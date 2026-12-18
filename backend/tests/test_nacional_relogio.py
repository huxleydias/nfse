"""Relogio da DPS nacional: margem contra o E0008 da Sefin."""
from datetime import datetime, timedelta

from app.nfse.nacional import (
    FUSO_BRASILIA,
    MARGEM_DHEMI_SEGUNDOS,
    agora_emissao,
)


def test_recua_a_margem(monkeypatch):
    agora = datetime(2026, 12, 18, 13, 27, 58, tzinfo=FUSO_BRASILIA)
    monkeypatch.setattr("app.nfse.nacional.agora_brasilia", lambda: agora)
    assert agora_emissao() == agora - timedelta(seconds=MARGEM_DHEMI_SEGUNDOS)


def test_nao_atravessa_meia_noite(monkeypatch):
    agora = datetime(2026, 12, 18, 0, 0, 30, tzinfo=FUSO_BRASILIA)
    monkeypatch.setattr("app.nfse.nacional.agora_brasilia", lambda: agora)
    assert agora_emissao() == datetime(2026, 12, 18, 0, 0, 0, tzinfo=FUSO_BRASILIA)


def test_meia_noite_exata_fica_igual(monkeypatch):
    agora = datetime(2026, 12, 18, 0, 0, 0, tzinfo=FUSO_BRASILIA)
    monkeypatch.setattr("app.nfse.nacional.agora_brasilia", lambda: agora)
    assert agora_emissao() == agora
