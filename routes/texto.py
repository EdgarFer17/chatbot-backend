from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from services.texto import adicionar_texto, pega_todos_textos, deletar_texto

from indexador import indexador

app_texto_bp = Blueprint("app_texto_bp", __name__)

@app_texto_bp.route('/adicionar', methods=['POST'])
@jwt_required()
def cria_texto():
    try:
        usuarioLogado = get_jwt_identity()
        corpo = request.get_json()
        nome = corpo['nome']
        conteudo = corpo['conteudo']
        pdf = request.files['pdf']

        adicionar_texto(nome, conteudo, usuarioLogado)

        indexador()

        return jsonify({
            'mensagem': "Texto adicionado com sucesso!"
        }), 201
    except Exception as erro:
        return jsonify({
            'mensagem': f"Erro ao adicionar texto! {erro}"
        }), 500
    
@app_texto_bp.route("/todos", methods=['GET'])
@jwt_required()
def pegar_usuarios():
    try:
        textos = pega_todos_textos()
        if len(textos) == 0:
            return jsonify({
            'mensagem': "Sem textos armazenados!",
        })
        return jsonify({
            'mensagem': "Textos do sistema!",
            'usuarios': textos
        })
    except Exception as erro:
        return jsonify({
            'mensagem': f"Erro ao pegar textos! {erro}"
        }), 500

@app_texto_bp.route("/deletar/<id>", methods=['DELETE'])
@jwt_required()
def apagar_conta(id):
    try:
        deletar_texto(id)
        return jsonify({
            'mensagem': "Texto removido com sucesso!"
        })
    except Exception as erro:
        return jsonify({
            'mensagem': f"Erro ao remover texto! {erro}"
        }), 500