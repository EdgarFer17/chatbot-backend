from flask import Blueprint, render_template
from flask_socketio import emit
from services.buscador import buscador
from extencoes import socketio


app_chat_prototipo_bp = Blueprint("app_chat_prototipo_bp", __name__)

mensagens = []

@app_chat_prototipo_bp.route('/')
def index():
    return render_template('index.html', mensagens=mensagens)


@app_chat_prototipo_bp.route('/indexador')
def indexador():
    return render_template('indexador.html')


@socketio.on('envia_mensagens')
def envia_mensagens(mensagem):
    pergunta = mensagem['pergunta']
    resposta = buscador(pergunta)
    mensagem['resposta'] = resposta
    mensagens.append(mensagem)
    emit('recebe_mensagem', mensagem, broadcast=True)