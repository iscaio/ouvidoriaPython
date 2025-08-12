from operacoesbd import *

conn = criarConexao(endereco= 'localhost', usuario='root', senha='12345',bancodedados='bdouvidoria')
consultaListaCriar = 'insert into ouvidoria (autor, descricao, tipo) values (%s, %s, %s)'



print("---- Registro de Manifestações ----\n")

autorManifestacao = input("Digite o seu nome: ")
novaManifestacao = input("Digite sua manifestação: ")
print("Qual o tipo da sua manifestação? as opções são: ")

for tipoManifestacao in novaManifestacao: 
    print(''' 
          1• Elogio; 
          2• Reclamar; 
          3• Sugestão;
          4• Informação.
                        ''')
    
    tipoManifestacao = int(input("\nDigite a opção desejada: "))

    #mostra o tipo de manifetação
    if tipoManifestacao == 0 or tipoManifestacao > 4:
        print("\nOpção indisponivel, escolha outra.")
        continue # volta para o menu, caso digite opção errada

    elif tipoManifestacao == 1:
        tipoManifestacao ="Elogio"
        print(f'\nObrigado {autorManifestacao} pelo seu Elogio.')
    elif tipoManifestacao == 2:
        tipoManifestacao ="Reclamação"
        print(f'\nObrigado {autorManifestacao} por sua Reclamação.')
    elif tipoManifestacao == 3:
        tipoManifestacao ="Sugestão"
        print(f'\nObrigado {autorManifestacao} por sua Sugestão.')
    elif tipoManifestacao == 4:
        tipoManifestacao ="Informação"
        print(f'\nObrigado {autorManifestacao} por sua Informação.')
    break


print("-"*6,"Manifestação cadastrada com sucesso","-"*6)

dados = [autorManifestacao,novaManifestacao,tipoManifestacao]
insertNoBancoDados(conn,consultaListaCriar,dados) 

encerrarConexao(conn)