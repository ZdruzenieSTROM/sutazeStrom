FROM python:3.15-trixie

EXPOSE 8000

WORKDIR /app

COPY requirements.txt /app/

RUN ["pip", "install", "-r", "requirements.txt"]

COPY . /app/

RUN command -v curl

CMD ["sh", "/app/docker-entrypoint.sh"]
