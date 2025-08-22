from datetime import datetime
from src.repository.DatabaseManager import DatabaseManager

# Definição de um modelo de tabela
class Usuario(DatabaseManager.get_db().Model):
    __tablename__ = 'usuarios'

    id = DatabaseManager.get_db().Column(DatabaseManager.get_db().Integer, primary_key=True)
    nome = DatabaseManager.get_db().Column(DatabaseManager.get_db().String(50), nullable=False)
    email = DatabaseManager.get_db().Column(DatabaseManager.get_db().String(120), unique=True, nullable=False)
    criado_em = DatabaseManager.get_db().Column(DatabaseManager.get_db().DateTime, default=datetime.utcnow)

    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    def __repr__(self):
        return f'<Usuario {self.nome}>'
