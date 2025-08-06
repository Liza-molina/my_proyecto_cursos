from app.config.mysqlconnection import connectToMySQL

app = Flask(__name__)
app.secret_key = "tu_clave"

# Importa y resgistra tus blueprint (controllers)
from app.controllers import cursos_controller
from app.controllers import estudiantes_controller

#Registra los blueprint
app.register_blueprint(cursos_controller.cursos_bp)
app.register_blueprint(estudiantes_controller.estudiantes_bp)