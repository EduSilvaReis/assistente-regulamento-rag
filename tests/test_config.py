"""Testes da configuração. Não usam rede nem o .env."""

from assistente.config import MODELO_PADRAO, carregar_config


def test_usa_modelo_padrao_quando_nao_informado(monkeypatch):
    # monkeypatch altera o ambiente só durante este teste
    monkeypatch.delenv("GEMINI_MODELO", raising=False)

    assert carregar_config().gemini_modelo == MODELO_PADRAO


def test_le_chave_e_modelo_do_ambiente(monkeypatch):
    # prepara (valores falsos)
    monkeypatch.setenv("GEMINI_API_KEY", "chave-falsa")
    monkeypatch.setenv("GEMINI_MODELO", "modelo-falso")

    # executa
    config = carregar_config()

    # verifica
    assert config.gemini_api_key == "chave-falsa"
    assert config.gemini_modelo == "modelo-falso"
