import mysql.connector


class MysqlRepository:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def conectar(self):
        """Estabelece a conexão com o banco de dados MySQL."""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            print("Conexão bem-sucedida!")
        except mysql.connector.Error as err:
            print(f"Erro ao conectar: {err}")
            self.connection = None

    def desconectar(self):
        """Fecha a conexão com o banco de dados."""
        if self.connection.is_connected():
            self.connection.close()
            print("Conexão fechada.")

    def executar_query(self, query, params=None):
        """Executa uma consulta SQL."""
        if self.connection is None:
            print("Erro: Nenhuma conexão estabelecida.")
            return None
        cursor = self.connection.cursor()
        try:
            cursor.execute(query, params)
            return cursor.fetchall()
        except mysql.connector.Error as err:
            print(f"Erro ao executar consulta: {err}")
        finally:
            cursor.close()
