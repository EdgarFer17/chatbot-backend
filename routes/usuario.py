from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, create_access_token, create_refresh_token, set_access_cookies, set_refresh_cookies, unset_jwt_cookies
from datetime import timedelta
from extencoes import bcrypt

from services.usuario import cadastrar_usuario, pega_usuario_por_email, pega_usuario_por_id, deletar_usuario, editar_usuario, pega_todos_usuarios

app_usuario_bp = Blueprint("app_usuario_bp", __name__)


@app_usuario_bp.route('/eu', methods=['GET'])
@jwt_required()
def retorna_usuario():
    try:
        usuarioLogado = get_jwt_identity()
        usuario = pega_usuario_por_id(usuarioLogado)
        usuario.pop('SENHA')
        return jsonify(usuario), 200
    except Exception as erro:
        return jsonify({
            'mensagem': f"Usuário não logado: {erro}"
        }), 500

@app_usuario_bp.route('/criar', methods=['POST'])
@jwt_required()
def cria_usuario():
    usuarioLogado = get_jwt_identity()
    usuario = pega_usuario_por_id(usuarioLogado)
    if usuario['TIPO'] == 'ADMIN':
        try:
            corpo = request.get_json()
            nome = corpo['nome']
            email = corpo['email']
            senha = corpo['senha']

            senhaHash = bcrypt.generate_password_hash(senha).decode('utf-8')

            cadastrar_usuario(nome, email, senhaHash)

            return jsonify({
                'mensagem': "Usuário criado com sucesso!"
            }), 201
        except Exception as erro:
            return jsonify({
                'mensagem': f"Erro ao criar usuário! {erro}"
            }), 500
    else:
        return jsonify({
            "mensagem": "Você precisa ser um usuário admin para criar usuários!"
        })
    
@app_usuario_bp.route('/entrar', methods=['POST'])
def entrar_conta():
    try:
        corpo = request.get_json()

        email = corpo['email']
        senha = corpo['senha']

        usuario = pega_usuario_por_email(email)

        if not usuario:
            return jsonify({
                'mensagem': "Email não encontrado!"
            }), 404
        
        senhaHash = usuario['SENHA']

        validaSenha = bcrypt.check_password_hash(senhaHash, senha)
        
        if not validaSenha:
            return jsonify({
                'mensagem': "Senha incorreta!"
            }), 404
        
        tokenAcesso = create_access_token(identity=str(int(usuario['IDUSUARIO'])), expires_delta=timedelta(days=1))
        tokenRefresh = create_refresh_token(identity=str(int(usuario['IDUSUARIO'])), expires_delta=timedelta(days=3))

        usuario = dict(usuario)
        usuario.pop('SENHA', None)

        resp = jsonify(usuario)

        set_access_cookies(resp, tokenAcesso)
        set_refresh_cookies(resp, tokenRefresh)

        return resp, 201
    except Exception as erro:
        return jsonify({
            'mensagem': f"Erro ao entrar no sistema! {erro}"
        }), 500
    

@app_usuario_bp.post("/recarregar")
def recarregar():
    identity = get_jwt_identity()
    novoToken = create_access_token(identity=identity)
    set_access_cookies(jsonify({"recarregar": True}), novoToken)
    return "Recarregado novo token de acesso!"


@app_usuario_bp.post("/sair")
def logout():
    resp = jsonify({"mensagem": "Usuário saiu da conta com sucesso!"})
    unset_jwt_cookies(resp)
    return resp, 200

@app_usuario_bp.route("/todos", methods=['GET'])
@jwt_required()
def pegar_usuarios():
    try:
        usuarioLogado = get_jwt_identity()
        usuario = pega_usuario_por_id(usuarioLogado)
        if usuario['TIPO'] == 'ADMIN':
            usuarios = pega_todos_usuarios()
            return jsonify({
                'mensagem': "Usuários do sistema!",
                'usuarios': usuarios
            })
        else:
            return jsonify({
            "mensagem": "Você precisa ser um usuário admin para pegar usuários!"
        })
    except Exception as erro:
        return jsonify({
            'mensagem': f"Erro ao pegar usuários! {erro}"
        }), 500

@app_usuario_bp.route("/deletar/<id>", methods=['DELETE'])
@jwt_required()
def apagar_conta(id):
    try:
        usuarioLogado = get_jwt_identity()
        usuario = pega_usuario_por_id(usuarioLogado)
        if usuario['TIPO'] == 'ADMIN':
            deletar_usuario(id)
            return jsonify({
                'mensagem': "Usuário removido com sucesso!"
            })
        else:
            return jsonify({
            "mensagem": "Você precisa ser um usuário admin para deletar usuários!"
        })
    except Exception as erro:
        return jsonify({
            'mensagem': f"Erro ao remover usuário! {erro}"
        }), 500

@app_usuario_bp.route("/editar/<id>", methods=['PUT'])
@jwt_required()
def edita_conta(id):
    try:
        usuarioLogado = get_jwt_identity()
        usuario = pega_usuario_por_id(usuarioLogado)
        if usuario['TIPO'] == 'ADMIN':
            corpo = request.get_json()

            nome = corpo['nome']
            email = corpo['email']
            senha = corpo['senha']

            senhaHash = bcrypt.generate_password_hash(senha).decode('utf-8')
            editar_usuario(id, nome, email, senhaHash)
            return jsonify({
                'mensagem': "Usuário editado com sucesso!"
            })
        else:
            return jsonify({
            "mensagem": "Você precisa ser um usuário admin para editar usuários!"
        })
    except Exception as erro:
        return jsonify({
            'mensagem': f"Erro ao editar usuário! {erro}"
        }), 500