# Usa uma imagem base Python
FROM python:3.11-slim

# Define o diretório de trabalho dentro do contêiner
WORKDIR /app

# Copia e instala as dependências
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código da aplicação
COPY app/main.py .

# Comando para rodar a aplicação
# O Flet precisa de um host 0.0.0.0 para ser acessível externamente ao contêiner
CMD ["python", "main.py", "--host", "0.0.0.0", "--port", "8080"]