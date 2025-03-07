#!/bin/bash
set -e

echo "$0 init app-entrypoint.sh"

echo "$0 Collect static"
python src/manage.py collectstatic --no-input

echo "$0 Migrate"
python src/manage.py migrate --no-input

echo "$0 Run server"
cd src
exec gunicorn -c /srv/scripts/gunicorn/gunicorn_conf.py --forwarded-allow-ips='*'  hawkbot.wsgi

echo "$0 end app-entrypoint.sh"
