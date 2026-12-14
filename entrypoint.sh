#!/bin/sh
set -eu

python manage.py check --deploy --fail-level ERROR
python manage.py collectstatic --clear --noinput
python manage.py migrate --noinput

exec daphne -b 0.0.0.0 -p 8000 submitter.asgi:application
