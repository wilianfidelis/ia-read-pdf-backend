from flask_sqlalchemy import SQLAlchemy


class DatabaseManager:
    def __init__(self, app):
        # Configuração do SQLAlchemy
        self.db = SQLAlchemy(app)  # Inicializa o SQLAlchemy diretamente aqui

    def get_db(self):
        return self.db  # Método para retornar a instância do SQLAlchemy

    def criar_tabelas(self):
        """Método responsável por criar as tabelas no banco de dados."""
        try:
            self.db.create_all()
            print("Tabelas criadas com sucesso.")
        except Exception as e:
            print(f"Erro ao criar tabelas: {e}")

    def adicionar_registro(self, model):
        """Adiciona um novo registro no banco de dados."""
        self.db.session.add(model)
        self.db.session.commit()

    def deletar_registro(self, model):
        """Remove um registro do banco de dados."""
        self.db.session.delete(model)
        self.db.session.commit()

    def buscar_registro(self, model, id):
        """Busca um registro pelo ID."""
        return model.query.get(id)

    def atualizar_registro(self):
        """Confirma alterações no banco de dados."""
        self.db.session.commit()
