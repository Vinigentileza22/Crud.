import sqlite3
from crud import Crud
from crud_cursos import Crud_cursos

conexao = sqlite3.connect("cadastro.db")
cursor = conexao.cursor()


cursor = conexao.cursor()

c = input('Escolha uma opção ALUNOS ou CURSOS [A/C]: ')
if c == 'A':
    alunos = Crud()
    comando = alunos.unir()
    resultado = cursor.fetchall()
    for i in resultado:
        print(i)

elif c == 'C':
    cursos = Crud_cursos()
    comando = cursos.unir()
    resultado = cursor.fetchall()
    for i in resultado:
        print(i)