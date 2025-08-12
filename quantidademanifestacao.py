from operacoesbd import *

conn = criarConexao(endereco='localhost', usuario='root', senha='12345', bancodedados='bdouvidoria')

consultaQuantidade = 'select count(*) from ouvidoria'
quantidade = listarBancoDados(conn,consultaQuantidade)

if quantidade == 0:
    print("Ainda não há manifestações em nosso sistema.")
else:
    print(f"\n Atualmente temos um total de {quantidade[0][0]} manifestações registradas.")
    


encerrarConexao(conn)