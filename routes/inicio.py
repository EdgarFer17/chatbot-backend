from flask import Blueprint, render_template

app_inicio_bp = Blueprint("app_inicio_bp", __name__)

@app_inicio_bp.route("/", methods=['GET'])
def inicio():
    return render_template("inicio.html")