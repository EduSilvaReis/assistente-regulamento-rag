"""Teste manual: confirma que a chave e o modelo funcionam."""

from google import genai  # SDK oficial do Google

from assistente.config import carregar_config, carregar_env


def main() -> None:
    carregar_env()  # lê o .env
    config = carregar_config()

    # falha cedo, com mensagem clara, se a chave não foi preenchida
    if not config.gemini_api_key:
        raise SystemExit("Preencha GEMINI_API_KEY no arquivo .env")

    # cria o cliente do SDK com a nossa chave
    cliente = genai.Client(api_key=config.gemini_api_key)

    # faz uma única chamada; store=False pede para a API não guardar a conversa
    interacao = cliente.interactions.create(
        model=config.gemini_modelo,
        input="Responda em uma frase: o que é RAG?",
        store=False,
    )

    print(f"Modelo: {config.gemini_modelo}")
    print(interacao.output_text)


# só executa quando o arquivo é chamado direto (parecido com o Main do C#)
if __name__ == "__main__":
    main()
