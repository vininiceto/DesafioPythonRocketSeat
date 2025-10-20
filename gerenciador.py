def adicionar_tarefa(tarefa):
    tarefas.append({'tarefa': tarefa, 'completa': False})
    print(f'Tarefa "{tarefa}" adicionada com sucesso!')

def listar_tarefas(tarefas):
    if not tarefas:
        print("Nenhuma tarefa encontrada.")
        return
    for idx, tarefa in enumerate(tarefas, start=1):
        status = "✔" if tarefa['completa'] else "✘"
        print(f"{idx}. [{status}] {tarefa['tarefa']}")

def atualizar_tarefa(indice, nova_tarefa):
    if 0 <= indice < len(tarefas):
        tarefas[indice]['tarefa'] = nova_tarefa
        print(f'Tarefa {indice + 1} atualizada para "{nova_tarefa}".')
    else:
        print("Índice inválido.")

def completar_tarefa(indice):
    if 0 <= indice < len(tarefas):
        tarefas[indice]['completa'] = True
        print(f'Tarefa {indice + 1} marcada como completa.')
    else:
        print("Índice inválido.")


def remover_tarefas_completas(tarefas):
        for tarefa in tarefas:
            if tarefa['completa']:
                tarefas.remove(tarefa)
        print('Tarefas completadas foram delatadas.')



tarefas = []

while True:

    print("\nGerenciador de Tarefas")
    print("1. Adicionar Tarefa")
    print("2. Listar Tarefas")
    print('3. Atualizar Tarefa')
    print('4. Completar Tarefa')
    print('5. Remover Tarefas completas')
    print("6. Sair")
    
    escolha = input("Escolha uma opção: ")

    match escolha:
        case '1':
            tarefa = input("Digite a tarefa: ")
            adicionar_tarefa(tarefa)
        case '2':
            listar_tarefas(tarefas)
        case '3':
            indice = int(input("Digite o índice da tarefa a ser atualizada: ")) - 1
            nova_tarefa = input("Digite a nova descrição da tarefa: ")
            atualizar_tarefa(indice, nova_tarefa)

        case '4':
            indice = int(input("Digite o índice da tarefa a ser completada: ")) - 1
            completar_tarefa(indice)

        case '5':
            remover_tarefas_completas(tarefas)
            listar_tarefas(tarefas)

        case '6':
            break