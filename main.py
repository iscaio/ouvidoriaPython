from operacoesbd import *
from listamanifestacao import *

conn = criarConexao(endereco= 'localhost', usuario='root', senha='12345',bancodedados='bdouvidoria')

opcao = 1

print("------------- Ouvidoria -------------")

while opcao !=7:
    print(''' 
      Menu:
      1• Lista das manifestações
      2• Lista de manifestações por tipo
      3• Criar uma nova manifestação
      4• Exibir quantidade de manifestações
      5• Pesquisar uma manifestação por código
      6• Excluir uma manifestação pela código
      7• sair do sistema
''')
    
    opcao = int(input('Digite a opção desejada: '))

    if opcao ==1:
        print("\n---- ----")
    elif opcao == 2:
         print("\n---- ----")
    elif opcao == 3:
         print("\n---- ----")
    elif opcao == 4:
         print("\n---- ----")
    elif opcao == 5:
         print("\n---- ----")
    elif opcao == 6:
         print("\n---- ----")
    elif opcao != 7:
        print('Opção inválida.')



encerrarConexao(conn)