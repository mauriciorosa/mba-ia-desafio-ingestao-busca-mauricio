"""
CHAT CLI WITH MEMORY

Interface de linha de comando para conversar com o RAG.
"""

from search_with_memory import search_with_memory


def chat():
    """
    Loop principal do chat CLI.
    Mantém o terminal aberto esperando perguntas.
    """

    print("\nChat com memória iniciado.")
    print("Digite 'sair' para encerrar.\n")

    # Identificador da sessão de conversa
    session_id = "cli-session"

    while True:

        # input pausa o programa esperando o usuário digitar
        question = input("Pergunta: ")

        # comandos para sair
        if question.lower() in ["sair", "exit", "quit"]:
            print("\nEncerrando chat...\n")
            break

        # chama o sistema RAG
        answer = search_with_memory(
            question,
            session_id=session_id
        )

        # imprime resposta
        print("\nResposta:\n")
        print(answer)
        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    chat()