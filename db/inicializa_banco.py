def inicializa_banco() :
    from db.db import conn

    connDB = conn()

    with connDB.cursor() as cursor:

        cursor.execute("CREATE DATABASE IF NOT EXISTS CHATBOT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")

        cursor.execute("USE CHATBOT;")

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS USUARIO(
                IDUSUARIO INT PRIMARY KEY AUTO_INCREMENT,
                NOME VARCHAR(80),
                EMAIL VARCHAR(80) UNIQUE NOT NULL,
                SENHA VARCHAR(255) NOT NULL,
                TIPO ENUM("BASICO", "ADMIN") NOT NULL
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS TEXTO(
                IDTEXTO INT PRIMARY KEY AUTO_INCREMENT,
                NOME VARCHAR(80),
                CONTEUDO MEDIUMTEXT NOT NULL,
                AUTOR INT NOT NULL,
                DATAUPLOAD DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(AUTOR) REFERENCES USUARIO(IDUSUARIO) ON DELETE CASCADE
            );
        """)

        connDB.commit()