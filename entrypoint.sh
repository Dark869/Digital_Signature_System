#!/bin/sh
set -e

echo "Generando migraciones si faltan..."
python manage.py makemigrations --noinput

echo "Aplicando migraciones..."
python manage.py migrate --noinput

echo "Verificando usuario demo..."
python manage.py seed_demo

echo "Recolectando archivos estáticos..."
python manage.py collectstatic --noinput

echo "Iniciando servidor Gunicorn..."
exec gunicorn Proyect_DSW.wsgi:application --bind 0.0.0.0:8000 --workers 3
