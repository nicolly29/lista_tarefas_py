tarefas = []

while True:
    print("\n--- LISTA DE TAREFAS ---")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nTarefas:")
            for i in range(len(tarefas)):
                print(f"{i + 1} - {tarefas[i]}")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("Nenhuma tarefa para remover.")
        else:
            for i in range(len(tarefas)):
                print(f"{i + 1} - {tarefas[i]}")

            numero = int(input("Digite o número da tarefa: "))

            if numero >= 1 and numero <= len(tarefas):
                tarefas.pop(numero - 1)
                print("Tarefa removida!")
            else:
                print("Número inválido.")

    elif opcao == "4":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")