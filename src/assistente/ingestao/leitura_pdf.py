"""Leitura do PDF: extrai o texto de cada página, guardando o número da página."""

import re  # expressões regulares, para limpar o texto
from dataclasses import dataclass
from pathlib import Path  # caminhos de arquivo de forma portátil

from pypdf import PdfReader  # biblioteca que lê PDFs

# Linhas que se repetem no topo de todas as páginas do REGPG
CABECALHO = (
    "SERVIÇO PÚBLICO FEDERAL",
    "MINISTÉRIO DA EDUCAÇÃO",
    "UNIVERSIDADE FEDERAL DA BAHIA",
    "CONSELHO ACADÊMICO DE ENSINO",
)


@dataclass(frozen=True)
class Pagina:
    """Texto de uma página. 'numero' é o número impresso no rodapé (1 a 51)."""

    numero: int
    texto: str


def limpar_texto(texto: str) -> str:
    """Remove cabeçalho, número da página e espaços sobrando."""
    linhas = [linha.strip() for linha in texto.splitlines()]
    # tira as linhas do cabeçalho institucional
    linhas = [linha for linha in linhas if linha not in CABECALHO]
    # o pypdf pode pôr o número da página no começo ou no fim: tira dos dois lados
    while linhas and (not linhas[-1] or re.fullmatch(r"\d{1,3}", linhas[-1])):
        linhas.pop()
    while linhas and (not linhas[0] or re.fullmatch(r"\d{1,3}", linhas[0])):
        linhas.pop(0)
    texto_limpo = "\n".join(linhas)
    # troca 3 ou mais quebras seguidas por apenas uma linha em branco
    return re.sub(r"\n{3,}", "\n\n", texto_limpo).strip()


def ler_pdf(caminho: Path) -> list[Pagina]:
    """Lê o PDF e devolve uma Pagina por página, já limpa."""
    leitor = PdfReader(caminho)
    paginas = []
    # enumerate começa em 1: a página 1 do PDF é a página 1 do documento
    for numero, pagina in enumerate(leitor.pages, start=1):
        texto = limpar_texto(pagina.extract_text() or "")
        paginas.append(Pagina(numero=numero, texto=texto))
    return paginas
