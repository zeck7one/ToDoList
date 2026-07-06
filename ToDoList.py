import json
from colorama import Fore, Style

tarefasjson =  'tarefas.json'

def menut():
    print(Fore.BLUE, '=======Gerenciador de tarefas=======')

    print('1- Adiciona tarefa')
    print('2- Listar tarefa')
    print('3- Marca como concluida')
    print('4- Remover tarefa')
    print('5- Sair ',Style.RESET_ALL)
    

def carregar_tarefas():
    try:
        with open(tarefasjson, 'r') as f:
           return json.load(f)
        
    except FileNotFoundError:
        return []


def adiciona_tarefa():
    descricao = input(Fore.CYAN +'qual a tarefa deseja adicionar: ' + Style.RESET_ALL)
    tarefa = {
        'Descricao': descricao,
        'concluida': False
    }

    tarefas = carregar_tarefas()
    tarefas.append(tarefa)
    
    with open(tarefasjson, 'w') as f:
        json.dump(tarefas, f, indent=4)
    print('tarefa salva!')
        
def litar_tarefas():
    tarefalist = carregar_tarefas()
    #with open(tarefasjson, 'r') as f:
       # tt = json.load(f)
    
    print(Fore.BLUE, '\n======Lista de tarefas======', Style.RESET_ALL)
    for i, tarefas in enumerate(tarefalist, start=1):
        status = 'concluida'if tarefas['concluida']  else Fore.RED +'pendente'+ Style.RESET_ALL 
        print(f'{i}. {tarefas["Descricao"]} - {status}')
        
def tarefa_concluida():
    tarefaslist = carregar_tarefas()
    
    if not tarefaslist:
        print('nemhuma tarefa encontrada')
        return
    print('\n======Tarefas======')
    
    for i, tarefas in enumerate(tarefaslist, start=1):
        status = 'concluida' if tarefas['concluida'] else 'pendente'
        print(f'{i}. {tarefas["Descricao"]} - {status}')
        
    try:
        num = int(input('\nDigite o número da tarefa que deseja marcar como concluída: '))
        if 1 <= num <= len(tarefaslist):
            tarefaslist[num - 1]['concluida'] = True
            with open(tarefasjson, 'w') as f:
                json.dump(tarefaslist, f, indent=4)
            print('Tarefa marcada como concluída!')
        else:
            print('numero invalido')
    except ValueError:
        print('digite um numero valido')
        
        
def remover_tarefa():
    tarefalist = carregar_tarefas()
    if not tarefalist:
        print('nenhuma tarefa encontrada')
        return
    
    print('\n======Lista de tarefas======')
    for i, tarefas in enumerate(tarefalist, start=1):
        status = 'concluida' if tarefas['concluida'] else 'pendente'
        print(f'{i}. {tarefas["Descricao"]} - {status}')
    try:
        num = int(input('\nDigite o número da tarefa que deseja remover: '))

        if 1 <= num <= len(tarefalist):
            removida = tarefalist.pop(num - 1 )
            with open(tarefasjson, 'w') as f:
                json.dump(tarefalist, f, indent=4)
            print(f'tarefa {removida["Descricao"]} removida com sucesso')
        else:
            print('numero invalido')
            
    except ValueError:
        print('digite um numero valido')
    
    
    
def main():
         
    while True:
        menut()
        
        try:                                    
            opcao = int(input(Fore.CYAN +'Digite o numero de opção: '+ Style.RESET_ALL))
            
            if opcao == 1:
                adiciona_tarefa()
                
            elif opcao == 2: 
                litar_tarefas()
            elif opcao == 3:
                tarefa_concluida()
                
            elif opcao == 4:
                remover_tarefa()
            elif opcao == 5: 
                print('saindo do programa')
                break 

                
            else:
                print('opcao invalida')
                
        except ValueError:
            print('digite uma opcao valida')
            
if __name__ == '__main__':
    main()
