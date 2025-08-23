from db.db import conn
import MySQLdb
from datetime import datetime

def adicionar_texto(nome, conteudo, autor):
    conexao = conn()
    cursor = conexao.cursor(MySQLdb.cursors.DictCursor)

    cursor.execute("INSERT INTO CHATBOT.TEXTO(NOME, CONTEUDO, AUTOR) VALUES(%s, %s, %s);", (nome, conteudo, int(autor)))

    conexao.commit()
    cursor.close()
    conexao.close()

def pega_todos_textos():
    conexao = conn()
    cursor = conexao.cursor(MySQLdb.cursors.DictCursor)

    cursor.execute("SELECT IDTEXTO, NOME, CONTEUDO, AUTOR, DATAUPLOAD FROM CHATBOT.TEXTO;")
    usuarios = cursor.fetchall()

    for usuario in usuarios:
        dataUpload = usuario['DATAUPLOAD']

        usuario['DATAUPLOAD'] = datetime.strftime(dataUpload, "%d/%m/%Y %H:%M:%S")

    conexao.commit()
    cursor.close()
    conexao.close()

    return usuarios


def deletar_texto(id):
    conexao = conn()
    cursor = conexao.cursor(MySQLdb.cursors.DictCursor)

    cursor.execute("DELETE FROM CHATBOT.TEXTO WHERE IDUSUARIO = %s;", (int(id),))

    conexao.commit()
    cursor.close()
    conexao.close()
