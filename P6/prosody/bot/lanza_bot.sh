#!/bin/bash

cd "$(dirname "$0")" || exit 1

read -r -s -p "Contraseña de bot@ingserv01: " CLAVEBOT
echo
export CLAVEBOT

docker run -d \
  --name bot_xmpp \
  --network pruebas \
  -e CLAVEBOT \
  --mount "type=bind,src=$(pwd)/../etc/prosody/certs/ingserv01.crt,dst=/app/ingserv01.crt,readonly" \
  bot_xmpp

unset CLAVEBOT