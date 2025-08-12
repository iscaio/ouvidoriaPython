from operacoesbd import *

conn = criarConexao(endereco='localhost', usuario='root', senha='12345', bancodedados='bdouvidoria')
consultaportipo = "SELECT * FROM ouvidoria WHERE tipo = %s"


print(''' 
          1• Elogio; 
          2• Reclamar; 
          3• Sugestão;
          4• Informação.
          ''')
    
tipoescolhido = int(input("Selecione sua opção: "))

    # Verifica se a opção é válida
if tipoescolhido == 1:
    tipo = 'Elogio'
elif tipoescolhido == 2:
    tipo = 'Reclamar'
elif tipoescolhido == 3:
    tipo = 'Sugestão'
elif tipoescolhido == 4:
    tipo = 'Informação'
else:
    print("Opção inválida. Tente novamente.")


tipodemanifestacao = listarBancoDados(conn, consultaportipo, (tipo,))

if tipodemanifestacao:
    print(f"\n----- Lista de Manifestações do tipo {tipo} -----")
        
    for i in tipodemanifestacao:
        print(f"\nAutor: {i[1]} \nDescrição: {i[2]} \nTipo: {i[3]} \nCódigo: {i[0]}")
else:
    print(f"\nNão há manifestações do tipo '{tipo}' cadastradas.")

encerrarConexao(conn)