
from operacoesbd import *
conn = criarConexao(endereco='localhost', usuario='root', senha='12345', bancodedados='bdouvidoria')    
opcao = 0

print("------------- Ouvidoria -------------")


while opcao != 7:                                                               
    print(''' 
      Menu:
      1• Lista das manifestações
      2• Lista de manifestações por tipo
      3• Criar uma nova manifestação
      4• Exibir quantidade de manifestações
      5• Pesquisar uma manifestação por código
      6• Excluir uma manifestação pelo código
      7• Sair do sistema
    ''')

    opcao = int(input('Digite a opção desejada: '))                             

    # Lista todas as manifestações
    if opcao == 1: 
        consultaLista = "SELECT * FROM ouvidoria"                                                                                                             
        manifestacao = listarBancoDados(conn, consultaLista)                    
        if len(manifestacao) > 0:                                               
            print("\n------ Lista de Manifestações ------")
            for i in manifestacao:                                              
                print(f"\nDescrição: {i[1]} \nTipo: {i[2]} \nCódigo: {i[0]}\n") 
        else:        
            print("\nNão há manifestações cadastradas.")                          

    #abre menu para usuário escolher um tipo de manifestação
    elif opcao == 2:
        consultaPorTipo = "SELECT * FROM ouvidoria WHERE tipo = %s"             
        print(''' 
          1• Elogio
          2• Reclamação
          3• Sugestão
        ''')

        tipoEscolhido = int(input("Selecione sua opção: "))                     
        if tipoEscolhido == 1:
            tipo = 'Elogio'
        elif tipoEscolhido == 2:
            tipo = 'Reclamação'
        elif tipoEscolhido == 3:
            tipo = 'Sugestão'
        else:
            print("Opção inválida. Tente novamente.")
            continue
        
        dados = (tipo,)
        tipoManifestacao = listarBancoDados(conn, consultaPorTipo,dados)    
                                                                                

        if tipoManifestacao:
            print(f"\n----- Lista de Manifestações do tipo {tipo} -----")    
            for i in tipoManifestacao:
                print(f"\nDescrição: {i[1]} \nTipo: {i[2]} \nCódigo: {i[0]}")
        else:
            print(f"\nNão há manifestações do tipo '{tipo}' cadastradas.")

    #abre opçao para criar nova manifestaçao
    elif opcao == 3:
        consultaListaCriar = 'INSERT INTO ouvidoria (descricao, tipo) VALUES (%s, %s)'

        print("---- Crie sua Manifestação ----\n")

        novaManifestacao = input("Digite sua manifestação: ")

        if len(novaManifestacao.strip()) >= 1:                          

            print(''' 
                Qual o tipo da sua manifestação?
                1• Elogio
                2• Reclamação
                3• Sugestão
            ''')

            tipoOpcao = int(input("\nDigite a opção desejada: "))

            if tipoOpcao == 1:
                tipoManifestacao = "Elogio"
            elif tipoOpcao == 2:
                tipoManifestacao = "Reclamação"
            elif tipoOpcao == 3:
                tipoManifestacao = "Sugestão"
            else:
                print("\nOpção inválida. Retornando ao menu.")
                continue

            dados = [novaManifestacao, tipoManifestacao]
            insertNoBancoDados(conn, consultaListaCriar, dados)
            consultaPuxarCodigo = 'SELECT MAX(codigo) FROM ouvidoria'     
            codigo = listarBancoDados(conn,consultaPuxarCodigo)[0][0]

            print(f"\n------ Manifestação cadastrada com sucesso. O seu codigo é: {codigo} ------")

        else:
            print("Manifestação inválida!")

     #abre opçao para consultar quantidade   
    elif opcao == 4:
        consultaQuantidade = 'SELECT COUNT(*) FROM ouvidoria'
        quantidade = listarBancoDados(conn, consultaQuantidade)[0][0]
        
        print("\n------------------------------------------------")

        if quantidade == 0: 
            print("\nAinda não há manifestações em nosso sistema.")
        else:
            print(f"\nAtualmente temos um total de {quantidade} manifestações registradas.")

    #Puxa a lista de manifestações por codigo
    elif opcao == 5:
        print("\n------- Pesquisar uma Manifestação ------")

        PesquisaporCodigo = int(input("\nDigite o código que deseja pesquisar: "))
        consultaPorCodigo = 'SELECT * FROM ouvidoria WHERE codigo = %s'
        dados = [PesquisaporCodigo]

        planilha = listarBancoDados(conn, consultaPorCodigo, dados)
        
        if len(planilha) > 0:
            for i in planilha:
                print(f'\nDescrição: {i[1]} \nTipo: {i[2]} \nCódigo: {i[0]} \n')
        else:
            print("\nNão há manifestação com este código.")
    
    #exclui a manifestação
    elif opcao == 6:
        print("\n------- Excluir uma Manifestação ------")

        codigoManifestacao = int(input("\nDigite o código da manifestação: "))

        listaRemocao = 'DELETE FROM ouvidoria WHERE codigo = %s'
        dados = [codigoManifestacao]

        linhaExcluida = excluirBancoDados(conn, listaRemocao, dados)

        if linhaExcluida > 0:
            print(f"\nA manifestação de código {codigoManifestacao} foi removida.")
        else:
            print("\nNão há manifestação com esse código.")

    elif opcao != 7:
        print('\nOpção inválida.')

print("\nObrigado por usar o Programa de Ouvidoria! Saindo...")
encerrarConexao(conn)