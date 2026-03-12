tarefas = []
tarefa = {}
while True:
    print("="*30)
    print('digite 1 para adicionar uma tarefa') 
    print('digite 2 para editar uma tarefa') 
    print('digite 3 para remover uma tarefa') 
    print('digite 4 para ver as tarefas') 
    print('digite 5 para concluir tarefas') 
    açao = int(input("O que deseja fazer? "))
    print("="*30)
    if açao == 1:
        nome_tarefa = input("Qual a tarefa que vai ser exercida? ").capitalize()
        prioridade = input("O quao é importante (EX: urgente, importante, menos importante...) ").capitalize()
        categoria = input("Qual a categoria da tarefa(Ex: lazer, trabalho, escolar...) ").capitalize()
        tarefa = {
            'Atividade' : nome_tarefa,
            'Prioridade' : prioridade,
            'Categorias' : categoria
            }
        tarefas.append(tarefa)
        print("Lista atualizado")
    elif açao == 2: 
        print(tarefas)
        tarefa_editada = input("Qual o nome da tarefa que sera editada? ").capitalize()
        for item in tarefas:
            if item['Atividade'] == tarefa_editada:
                prioridade_editada = input("Qual sera a nova classificaçao?(EX: urgente, importante, menos importante...) ").capitalize()
                item['Prioridade'] = prioridade_editada
                print("Lista atualizada")
                print(tarefas)    
    elif açao == 3:
        print(tarefas)
        posiçao = int(input("Qual a posiçao do item que deseja remover (Primeiro = 0, Segundo = 1 ...)" ))                    
        tarefas.pop(posiçao)
        print("Lista atualizada")
        print(tarefas)
    elif açao == 4:
        filtro = input("Deseja filtar a busca? (Prioridade, Categoria ou nenhum filtro) ").capitalize()
        if filtro == 'Prioridade':
            prioridade_filtro = input("Qual prioridade voce quer buscar? ").capitalize()
            for item in tarefas:
                if item['Prioridade'] == prioridade_filtro:
                    for chave,valor in item.items():
                        print(f"{chave}:{valor}")
                        print('='*30)
        elif filtro == 'Categoria':
            categoria_filtro = input("Qual categoria voce deseja busca? ").capitalize()       
            for item in tarefas:
                if item['Categorias'] == categoria_filtro:
                    for chave,valor in item.items():
                        print(f"{chave}:{valor}")    
                        print('='*30)
        else:
            print(tarefas)  
    elif açao == 5:
        print("Tarefas finalizadas (Por agora....)")
        break
    else:
        print("É para digitar de 1 a 5 bobao")
        continue 