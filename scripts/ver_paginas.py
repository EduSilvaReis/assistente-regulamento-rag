"""Mostra o texto lido de algumas páginas, para conferir a extração."""

import sys  # argumentos da linha de comando
from pathlib import Path

from assistente.ingestao.leitura_pdf import ler_pdf


def main() -> None:
    paginas = ler_pdf(Path("data/documentos/regpg.pdf"))
    print(f"{len(paginas)} páginas lidas")
    # números de página passados na linha de comando; padrão: 36
    numeros = [int(n) for n in sys.argv[1:]] or [36]
    for numero in numeros:
        print(f"\n--- página {numero} ---")
        print(paginas[numero - 1].texto)  # lista começa em 0, página em 1


if __name__ == "__main__":
    main()