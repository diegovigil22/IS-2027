FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir wheel \
    && pip install --no-cache-dir slixmpp==1.8.6

COPY bot_docker.py /app/bot_docker.py

CMD ["python", "-u", "bot_docker.py"]