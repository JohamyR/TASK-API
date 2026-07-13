from src.models.UserModel import User
from src.database.db_postgres import db
from src.utils.Security import Security

class AuthService:

    @staticmethod
    def register(name, email, password):
        # Verificar si el email ya existe
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return {"error": "El email ya está registrado"}, 400

        # Encriptar contraseña y crear usuario
        hashed_password = Security.hash_password(password)
        new_user = User(name=name, email=email, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()

        return {"message": "Usuario registrado exitosamente"}, 201

    @staticmethod
    def login(email, password):
        user = User.query.filter_by(email=email).first()
        if not user:
            return {"error": "Usuario no encontrado"}, 404

        if not Security.check_password(password, user.password):
            return {"error": "Contraseña incorrecta"}, 401

        token = Security.generate_token(user.id)
        return {"token": token, "message": f"Bienvenido {user.name}"}, 200