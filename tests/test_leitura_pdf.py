"""Testes da leitura do PDF."""

from assistente.ingestao.leitura_pdf import limpar_texto


def test_remove_cabecalho_e_numero_da_pagina():
    bruto = "SERVIÇO PÚBLICO FEDERAL\nCONSELHO ACADÊMICO DE ENSINO\nArt. 1º A matrícula.\n\n7"

    assert limpar_texto(bruto) == "Art. 1º A matrícula."


def test_mantem_numeros_dentro_do_texto():
    assert (
        limpar_texto("Art. 128. Nota 5\n75% de frequência") == "Art. 128. Nota 5\n75% de frequência"
    )


def test_remove_numero_da_pagina_no_inicio():
    assert limpar_texto("7\n\nCAPÍTULO I\nDA MATRÍCULA") == "CAPÍTULO I\nDA MATRÍCULA"
