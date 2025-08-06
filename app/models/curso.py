from app.config.mysqlconnection import connectToMySQL
from flask import Flask

# Nombre de tu base de datos (!asegúrate de que coincida con la que creaste¡)
DB_NAME = 'esquema_estudiantes_cursos'

class Curso:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.descripcion = data['descripcion']
        self.created_at = data['created_at']
        self.updated_at = data['update_at']
        self.estudiantes = [] # Para almacenar los estudiantes asociados a este curso.
    
    
    #forma de obtener todos los cursos creados por el usuario
    @classmethod
    def get_all(cls):
        query = "SELECT * FROM cursos ORDER BY nombre ASC;"
        results = connectToMySQL(DB_NAME).query_db(query)
        cursos = []
        if results:
            for curso_data in results:
                cursos.append(cls(curso_data))
        return cursos
    
    @classmethod
    def get_one_with_estudiantes(cls, curso_id):
        query = """
            SELECT c.*, e.id AS estudiante_id, 
            e.nombre AS estudiante_nombre, 
            e.apellido AS estudiante_apellido, 
            e.email AS estudiante_email
            FROM cursos c
            LEFT JOIN estudiantes e ON  c.id = e.curso_id
            WHERE c.id = %(id)s;
        """
        
        data = {'id : curso_id'}
        results = connectToMySQL(DB_NAME).query_db(query, data)
        
        if not results:
            return None
        
        #Crear la instancia del curso una sola vez
        curso= cls(results[0])# Usamos el primer resultado para los datos del curso 
        
        #agrega los estudiantes si existen
        
        for row in results:
            if row['estudiante_id']:# si hay datos de estudiantes
                estudiante_data = {
                    'id' : row ['estudiante_id'],
                    'nombre': row['estudiante_nombre'],
                    'apellido': row['estudiante_apellido'],
                    'email': row['estudiante_email'],
                    'curso_id': row['id'], #El ID del curso al que pertenece
                    'created_at': row['created_at'],# Estos campos no están en el Select del estudiante, heredarán del curso o se manejaran en el modelo del estudiante
                    'updated_at': row['updated_at']
                }
                
                # Importar Estudiantes aquí para evitar importación circular
                from app.models.estudiante import Estudiante
                curso.estudiantes.append(Estudiante(estudiante_data))
                
        return curso

    @classmethod
    def update(cls, data):
        query = #"UPDATE cursos SET nombres=%(nombre)s, descripcion=%(descripcion)s,
        #updated_at= NOW() WHERE id=%(id)s;"
        return connectToMySQL(DB_NAME).query_db(query, data)
    
    @classmethod
    def delete(cls, curso_id):
        query = "DELETE FROM cursos WHERE id=%(id)s;"
        data = {'id': curso_id}
        return connectToMySQL(DB_NAME).query_db(query, data)
    
    @staticmethod
    def validate_curso(curso):
        is_valid = True
        if len(curso['nombre'])<3:
            flash("El nombre del curso debe tener al menos 3 caracteres.","curso_error")
            is_valid = False
        return is_valid                
        
        
        
        
        
        