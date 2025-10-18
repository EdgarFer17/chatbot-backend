from flask import Flask

from extencoes import jwt, socketio, bcrypt

from db.inicializa_banco import inicializa_banco

from dotenv import load_dotenv
from os import getenv
from flask_cors import CORS

from routes.usuario import app_usuario_bp
from routes.chat import app_chat_bp
from routes.chat_prototipo import app_chat_prototipo_bp
from routes.inicio import app_inicio_bp
from routes.texto import app_texto_bp

app = Flask(__name__)
CORS(app, supports_credentials=True)

# Inicializa o banco, criando o banco e as tabelas se não existirem
inicializa_banco()

# Configura o JWT
load_dotenv()
app.config['JWT_SECRET_KEY'] = getenv('JWT_SECRET_KEY')
app.config['JWT_TOKEN_LOCATION'] = ['cookies']
app.config["JWT_COOKIE_SECURE"] = False
app.config["JWT_COOKIE_CSRF_PROTECT"] = False
jwt.init_app(app)

# Inicializa o Bcrypt para encriptar e descriptar a senha
bcrypt.init_app(app)

# Inicializa o SocketIO
socketio.init_app(app)

app.register_blueprint(app_inicio_bp, url_prefix="/")
app.register_blueprint(app_usuario_bp, url_prefix="/usuario")
app.register_blueprint(app_chat_bp, url_prefix="/chat")
app.register_blueprint(app_chat_prototipo_bp, url_prefix="/chat-prototipo")
app.register_blueprint(app_texto_bp, url_prefix="/texto")

if __name__ == '__main__':
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)