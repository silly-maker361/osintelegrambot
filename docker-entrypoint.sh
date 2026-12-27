#!/bin/sh
# Проверяет инструменты и запускает бота. Ничего не устанавливает.

faltan=""

tiene() { command -v "$1" >/dev/null 2>&1; }

# только проверка: установка в рантайме = лишние внешние запросы
asegurar() {
    tiene "$1" && return 0
    echo "[tools] AVISO: '$1' не установлен." >&2
    faltan="$faltan $1"
}

asegurar nmap
asegurar gobuster
asegurar dirb
asegurar nikto
asegurar whatweb
asegurar sslscan
asegurar dnsrecon
asegurar curl
asegurar whois
asegurar dig
asegurar exiftool
asegurar phoneinfoga
asegurar holehe
asegurar h8mail
asegurar sherlock
asegurar maigret
asegurar wafw00f

if [ -n "$faltan" ]; then
    echo "[tools] Herramientas no disponibles:$faltan" >&2
else
    echo "[tools] Todas las herramientas están instaladas."
fi

# Instalación sin clon: ./log está vacío en el host y tapa el módulo log/logEvent.py.
# Desde imagen se repone siempre, para que coincida con la versión instalada.
if [ "$INSTALL_MODE" = "image" ] || [ ! -f /app/log/logEvent.py ]; then
    cp -f /usr/local/share/osintelegrambot/logEvent.py /app/log/logEvent.py
fi

exec "$@"
