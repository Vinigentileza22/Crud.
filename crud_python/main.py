import mysql.connector, sqlite3

conexao = sqlite3.connect("cadastro.db")
cursor = conexao.cursor()

while true:
    print("==== MENU CRUD ====")
    print("1 - Cadrastar")
    print("2 - Consultar")
    print("3 - Atualizar")
    print("4 - Excluir")
    print("5 - Saír")

    opcao = input("Escolha:")

    if opcao == "1":
        aluno.criar()

    elif opcao == "2":
        aluno.ler()

    elif opcao == "3":
        aluno.atualizar()

    elif  opcao == "4":
        aluno.excluir()

    elif opcao == "5":
        break 

else:
    print("Opcão inválida! Tente novamente.")


cursor = conexao.curso()

class Aluno:

    def criar (self):
       nome = input("Nome do aluno:")
       comando = """
       INSERT INFO alunos (nome,cursopreferido)
       VALUES (%s, %s
       """
       cursor.execute(comando, (nome))
       conexao.commit()
       print("Aluno Cadrastado!")


    def ler(self):
        comando = "SELECT * FROM alunos"
        cursor.execute(comando)
        resultado = cursor.fetchall()
        print(resultado)


    def atualizar(self):
        nome = input("Nome do aluno:")
        comando = """
        UPDATE alunos ]
        SET cursopreferido = %s
        """
        cursor.execute(comando, (nome))
        conexao.commit()
        print("Aluno atualizado!")


    def excluir(self):
        nome = input("Nome do aluno:")
        comando = """
        DELETE FROM alunos
        WHERE nome = %s
        """
        cursor.execute(comando, (nome))
        conexao.commit()
        print("Aluno excluído!")

        aluno = aluno()


aluno.fechar()
conexao.close()



