from operacoesbd import *

conn = criarConexao(endereco= 'localhost', usuario='root', senha='12345',bancodedados='bdouvidoria')
consultalista = "select * from ouvidoria"


manifestacao = listarBancoDados(conn,consultalista)

if len(manifestacao) > 0:
    print("\n------ Lista de Manifestações ------")

    for i in manifestacao:
        print(f"\nAutor: {i[1]} \nDescrição: {i[2]} \nTipo: {i[3]} \nCódigo: {i[0]}\n")

else:
    print("Não há manifestações cadastradas")

encerrarConexao(conn)