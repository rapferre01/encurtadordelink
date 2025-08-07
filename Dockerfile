FROM python:3.11-alpine

# 1) Instala dependências do SO
RUN apk add --no-cache gcc musl-dev postgresql-dev

# 2) Cria e entra no diretório base
WORKDIR /app

# 3) Copia e instala requisitos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4) Copia apenas o seu projeto Django (a “outer” core)
COPY core/ ./core/

# 5) Ajusta o workdir para dentro do projeto
WORKDIR /app/core

# 6) Expõe a porta
EXPOSE ${APP_PORT}

# 7) Inicializa o servidor Django de dev
# (ou substitua por Uvicorn: python -m uvicorn core.asgi:application …)
CMD ["sh","-c","python manage.py runserver 0.0.0.0:${APP_PORT}"]
