"""Configurações do projeto, lidas de variáveis de ambiente."""

import os  # acesso às variáveis de ambiente
from dataclasses import dataclass  # gera o construtor da classe automaticamente

from dotenv import load_dotenv  # carrega o arquivo .env

# Modelo usado quando o .env não informa outro
MODELO_PADRAO = "gemini-3.8-flash"


@dataclass(frozen=True)  # frozen: depois de criado, não muda (como um record do C#)
class Config:
    """Valores de configuração usados pela aplicação."""

    gemini_api_key: str  # chave da API do Gemini
    gemini_modelo: str  # nome do modelo


def carregar_config() -> Config:
    """Monta a configuração a partir do ambiente."""
    return Config(
        # getenv devolve o segundo argumento se a variável não existir
        gemini_api_key=os.getenv("GEMINI_API_KEY", ""),
        # "or" cobre também a variável que existe, mas está vazia
        gemini_modelo=os.getenv("GEMINI_MODELO") or MODELO_PADRAO,
    )


def carregar_env() -> None:
    """Copia o conteúdo do .env para as variáveis de ambiente."""
    load_dotenv()
