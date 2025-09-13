from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from services.texto import adicionar_texto, pega_todos_textos, deletar_texto

from services.indexador import indexador

import os
from werkzeug.utils import secure_filename

from services.processa_pdf import extrai_texto_de_pdf

app_texto_bp = Blueprint("app_texto_bp", __name__)

@app_texto_bp.route('/upload-pdf', methods=['POST'])
@jwt_required()
def upload_pdf():
    
    if 'arquivo_pdf' not in request.files:
        return jsonify({'mensagem': 'Nenhum arquivo enviado'}), 400

    arquivo = request.files['arquivo_pdf']
    nome_documento = request.form['nome_documento']
    usuarioLogado = get_jwt_identity()
    
    if arquivo.filename == None or arquivo.filename == '' or not arquivo.filename.endswith('.pdf'):
        return jsonify({'mensagem': 'Arquivo inválido'}), 400

    nome_arquivo = secure_filename(arquivo.filename)

    pasta_uploads = os.path.join(os.getcwd(), 'uploads')
    if not os.path.exists(pasta_uploads):
        os.makedirs(pasta_uploads)

    caminho_upload = os.path.join(pasta_uploads, nome_arquivo)
    arquivo.save(caminho_upload)

    try:
        texto_extaido = extrai_texto_de_pdf(caminho_upload)
        if texto_extaido != None:
            texto_formatado = texto_extaido.replace("\n", " ")
        adicionar_texto(nome_documento, texto_formatado, usuarioLogado)
        indexador()
        return jsonify({
            'success': True,
            'mensagem': 'PDF processado com sucesso!',
            'texto_extraido': texto_formatado
        })

    except Exception as e:
        return jsonify({'mensagem': f'Erro ao processar o arquivo: {e}'}), 500
    
    finally:
        if os.path.exists(caminho_upload):
            os.remove(caminho_upload)
    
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
            'textos': textos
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