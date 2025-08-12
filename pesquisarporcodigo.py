from operacoesbd import *

conn = criarConexao(endereco= 'localhost', usuario='root', senha='12345',bancodedados='bdouvidoria')

PesquisaporCodigo = int(input("Digite o código que deseja pesquisar: "))
consultaporcodigo = 'select * from ouvidoria where codigo = %s'
dados = [PesquisaporCodigo]


planilha = listarBancoDados(conn,consultaporcodigo,dados)

if len(planilha) > 0:
    for i in planilha:
        print(f'\nAutor: {i[1]} \nDescrição: {i[2]} \nTipo: {i[3]} \nCódigo: {i[0]} \n')

else:
    print("Não há manifestação com este codigo.")


encerrarConexao(conn)