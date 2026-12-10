#!/bin/sh
set -e

cd /srv/src

echo "Collecting static files"
python manage.py collectstatic --no-input

echo "Applying migrations"
python manage.py migrate --no-input

echo "Starting gunicorn"
exec gunicorn -c /srv/scripts/gunicorn/gunicorn_conf.py --forwarded-allow-ips='*' hawkbot.wsgi
