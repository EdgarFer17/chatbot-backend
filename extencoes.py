from flask_socketio import SocketIO
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask import jsonify

socketio = SocketIO()
bcrypt = Bcrypt()
jwt = JWTManager()

@jwt.unauthorized_loader
def sem_autorizacao(err):
    return jsonify({
        "mensagem": "Token de autorização ausente ou inválidos!",
        "erro": str(err)
    }), 401

@jwt.invalid_token_loader
def token_invalido(err):
    return jsonify({
        "mensagem": "Token inválido!",
        "erro": err
    }), 422

@jwt.expired_token_loader
def token_expirado(header, payload):
    return jsonify({
        "mensagem": "Token expirado!"
    }), 401