from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from buscador import buscador

app = Flask(__name__)

socketio = SocketIO(app)
mensagens = []

@app.route('/')
def index():
    return render_template('index.html', mensagens=mensagens)

@socketio.on('envia_mensagens')
def envia_mensagens(mensagem):
    pergunta = mensagem['pergunta']
    resposta = buscador(pergunta)
    mensagem['resposta'] = resposta
    mensagens.append(mensagem)
    emit('recebe_mensagem', mensagem, broadcast=True)


if __name__ == '__main__':
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)