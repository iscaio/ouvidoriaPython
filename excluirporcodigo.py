from operacoesbd import *

conn = criarConexao(endereco='localhost', usuario='root', senha='12345', bancodedados='bdouvidoria')

codigoManifestacao = int(input("Digitar o Código da manifestação: "))
listaRemocao = 'delete from ouvidoria where codigo = %s'
dados = [codigoManifestacao]

linhaexcluida = excluirBancoDados(conn,listaRemocao,dados)



if linhaexcluida > 0:
    print(f"A manifetação do codigo {codigoManifestacao} foi removida.")
else:
    print("Não ha manifestação com esse codigo.")



encerrarConexao(conn)