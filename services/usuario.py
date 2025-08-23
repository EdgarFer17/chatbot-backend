from db.db import conn
import MySQLdb

def cadastrar_usuario(nome, email, senha):
    conexao = conn()
    cursor = conexao.cursor(MySQLdb.cursors.DictCursor)

    cursor.execute("INSERT INTO CHATBOT.USUARIO(NOME, EMAIL, SENHA) VALUES(%s, %s, %s);", (nome, email, senha))

    conexao.commit()
    cursor.close()
    conexao.close()


def pega_usuario_por_email(email):
    conexao = conn()
    cursor = conexao.cursor(MySQLdb.cursors.DictCursor)

    cursor.execute("SELECT IDUSUARIO, NOME, EMAIL, SENHA, TIPO FROM CHATBOT.USUARIO WHERE EMAIL = %s;", (email,))
    usuario = cursor.fetchone()

    conexao.commit()
    cursor.close()
    conexao.close()

    return usuario

def pega_usuario_por_id(id):
    conexao = conn()
    cursor = conexao.cursor(MySQLdb.cursors.DictCursor)

    cursor.execute("SELECT IDUSUARIO, NOME, EMAIL, SENHA, TIPO FROM CHATBOT.USUARIO WHERE IDUSUARIO = %s;", (int(id),))
    usuario = cursor.fetchone()

    conexao.commit()
    cursor.close()
    conexao.close()

    return usuario

def pega_todos_usuarios():
    conexao = conn()
    cursor = conexao.cursor(MySQLdb.cursors.DictCursor)

    cursor.execute("SELECT IDUSUARIO, NOME, EMAIL, TIPO FROM CHATBOT.USUARIO;")
    usuarios = cursor.fetchall()

    conexao.commit()
    cursor.close()
    conexao.close()

    return usuarios


def editar_usuario(id, nome, email, senha):
    conexao = conn()
    cursor = conexao.cursor(MySQLdb.cursors.DictCursor)

    cursor.execute("UPDATE CHATBOT.USUARIO SET NOME = %s, EMAIL = %s, SENHA = %s WHERE IDUSUARIO = %s;", (nome, email, senha, int(id)))

    conexao.commit()
    cursor.close()
    conexao.close()


def deletar_usuario(id):
    conexao = conn()
    cursor = conexao.cursor(MySQLdb.cursors.DictCursor)

    cursor.execute("DELETE FROM CHATBOT.USUARIO WHERE IDUSUARIO = %s;", (int(id),))

    conexao.commit()
    cursor.close()
    conexao.close()
