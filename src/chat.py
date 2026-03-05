from search import search


def chat():

    print("\nChat iniciado. Digite 'sair' para encerrar.\n")

    while True:

        question = input("Pergunta: ")

        if question.lower() in ["sair", "exit", "quit"]:
            print("Encerrando chat...")
            break

        answer = search(question)

        print("\nResposta:\n")
        print(answer)
        print("\n" + "-" * 50 + "\n")


if __name__ == "__main__":
    chat()