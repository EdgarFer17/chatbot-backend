from flask import Blueprint, jsonify, request
from services.buscador import buscador


app_chat_bp = Blueprint("app_chat_bp", __name__)


@app_chat_bp.route("/envia-mensagem", methods=['POST'])
def envia_mensagem():
    try:
        corpo = request.get_json()
        pergunta = corpo['mensagem']
        resposta = buscador(pergunta)
        if resposta is not None:
            resposta_formatada = resposta.replace("\n", "")
        else:
            resposta_formatada = "Nenhuma resposta encontrada"
        return jsonify({
                'mensagem': "Mensagem enviada com sucesso!",
                'resposta': resposta_formatada
            }), 200
    except Exception as erro:
        return jsonify({
                'mensagem': f"Erro ao enviar mensagem! {erro}"
            }), 500