from flask_socketio import SocketIO
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask import jsonify

socketio = SocketIO()
bcrypt = Bcrypt()
jwt = JWTManager()

@jwt.unauthorized_loader
def unauthorized_callback(err):
    return jsonify({
        "mensagem": "Token de autorização ausente ou inválido",
        "erro": str(err)
    }), 401

@jwt.invalid_token_loader
def invalid_token_callback(err):
    return jsonify({
        "mensagem": "Token inválido",
        "erro": err
    }), 422
