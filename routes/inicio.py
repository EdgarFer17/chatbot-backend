from flask import Blueprint, jsonify

app_inicio_bp = Blueprint("app_inicio_bp", __name__)

@app_inicio_bp.route("/", methods=['GET'])
def inicio():
    return jsonify("Olá! Bem vindo a API de ChatBot da Católica. Essa é uma API desenvolvida para um projeto de pesquisa feita por Edgar, Henrique e Naum.")