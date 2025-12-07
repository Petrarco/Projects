# app/main.py (Início)
import os
import psycopg2
from flet import *

# --- 1. CONFIGURAÇÃO DE CONEXÃO DO BANCO DE DADOS ---

class BarberDAO:
    def __init__(self):
        # Captura as variáveis de ambiente definidas no docker-compose.yml
        self.DB_HOST = os.getenv("DB_HOST", "db")
        self.DB_NAME = os.getenv("DB_NAME", "barber_db")
        self.DB_USER = os.getenv("DB_USER", "barber_user")
        self.DB_PASSWORD = os.getenv("DB_PASSWORD", "barber_pass")
        
        self.conn = None
        self.cursor = None

    def connect(self):
        """Estabelece a conexão com o PostgreSQL."""
        try:
            self.conn = psycopg2.connect(
                host=self.DB_HOST,
                database=self.DB_NAME,
                user=self.DB_USER,
                password=self.DB_PASSWORD,
                port="5432"
            )
            self.cursor = self.conn.cursor()
            print("Conexão com o PostgreSQL estabelecida com sucesso!")
        except Exception as e:
            print(f"Erro ao conectar ao banco de dados: {e}")
            # Em um ambiente de produção, seria crucial tratar essa falha.
            # No MVP, vamos apenas imprimir.
            raise e

    def close(self):
        """Fecha a conexão com o banco de dados."""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
            print("Conexão com o PostgreSQL fechada.")
            
    # Métodos para operações CRUD virão aqui (Cadastro e Agendamento)

    # app/main.py (Continuação da classe BarberDAO)

    def insert_cliente(self, nome: str, telefone: str, email: str = None) -> bool:
        """Insere um novo cliente no banco de dados."""
        sql = """
            INSERT INTO clientes (nome, telefone, email)
            VALUES (%s, %s, %s)
            RETURNING id_cliente;
        """
        try:
            self.connect()
            self.cursor.execute(sql, (nome, telefone, email))
            self.conn.commit()
            print(f"Cliente '{nome}' cadastrado com sucesso!")
            return True
        except psycopg2.IntegrityError:
            # Captura erro de chave única (ex: telefone ou email duplicado)
            print("Erro: Telefone ou Email já cadastrado.")
            return False
        except Exception as e:
            print(f"Erro ao inserir cliente: {e}")
            return False
        finally:
            self.close()

    def get_all_clientes(self):
        """Retorna uma lista de todos os clientes."""
        sql = "SELECT id_cliente, nome, telefone, email FROM clientes ORDER BY nome;"
        try:
            self.connect()
            self.cursor.execute(sql)
            clientes = self.cursor.fetchall()
            return clientes
        except Exception as e:
            print(f"Erro ao buscar clientes: {e}")
            return []
        finally:
            self.close()
    
    # app/main.py (Final)

def main(page: Page):
    page.title = "Barbearia MVP - Cadastro"
    page.horizontal_alignment = CrossAxisAlignment.CENTER
    page.vertical_alignment = MainAxisAlignment.CENTER
    page.theme_mode = ThemeMode.LIGHT

    dao = BarberDAO()
    
    # Campos de input
    txt_nome = TextField(label="Nome do Cliente", width=300)
    txt_telefone = TextField(label="Telefone (Obrigatório)", width=300)
    txt_email = TextField(label="Email (Opcional)", width=300)
    
    # Exibir mensagem de feedback
    feedback_text = Text("", color=colors.GREEN_700)

    def cadastrar_cliente(e):
        nome = txt_nome.value
        telefone = txt_telefone.value
        email = txt_email.value if txt_email.value else None

        if not nome or not telefone:
            feedback_text.value = "Nome e Telefone são obrigatórios."
            feedback_text.color = colors.RED_500
        else:
            sucesso = dao.insert_cliente(nome, telefone, email)
            if sucesso:
                feedback_text.value = f"Cliente {nome} cadastrado!"
                feedback_text.color = colors.GREEN_700
                # Limpa os campos
                txt_nome.value = ""
                txt_telefone.value = ""
                txt_email.value = ""
            else:
                feedback_text.value = "Erro no cadastro. Telefone/Email já existe."
                feedback_text.color = colors.RED_500
        
        page.update()

    page.add(
        Column(
            [
                Text("💈 Cadastro de Novo Cliente", size=24, weight=FontWeight.BOLD),
                txt_nome,
                txt_telefone,
                txt_email,
                ElevatedButton(text="Salvar Cliente", on_click=cadastrar_cliente, icon=icons.SAVE),
                feedback_text,
            ],
            horizontal_alignment=CrossAxisAlignment.CENTER
        )
    )

if __name__ == "__main__":
    # O Flet precisa rodar no host/porta definidos no Dockerfile
    # Neste caso, 0.0.0.0:8080
    app(target=main)