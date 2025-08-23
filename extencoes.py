from flask_socketio import SocketIO
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager

socketio = SocketIO()
bcrypt = Bcrypt()
jwt = JWTManager()