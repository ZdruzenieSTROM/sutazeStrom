#!/bin/sh
set -eu

python manage.py check --deploy --fail-level ERROR
python manage.py collectstatic --clear --noinput
python manage.py migrate --noinput

exec gunicorn --bind 0.0.0.0:8000 --threads 4 submitter.wsgi:application
