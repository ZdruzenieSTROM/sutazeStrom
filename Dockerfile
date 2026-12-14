FROM python:3.10

EXPOSE 8000

WORKDIR /app

COPY requirements.txt /app/

RUN ["pip", "install", "-r", "requirements.txt"]

COPY . /app/

RUN command -v curl

CMD ["sh", "/app/docker-entrypoint.sh"]
