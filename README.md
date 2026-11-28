# Mamut&Lomihlav

Webová platforma na zabezpečenie chodu jednodňových súžaží organizovaných združením STROM.

## Requirements installation

 - Python 3.15 (tested with 3.15.2)
 - Django 6.1.3
 - virtual enviroment

### Windows machine
Install Python from https://www.python.org/downloads/ and then in CMD type:

```cmd
python -m pip install virtualenv
```
### Linux machine
In Bash type:

```bash
sudo apt install pip
```
```bash
python3 -m pip install virtualenv
```

## Server setup for local network

You have to get through local setup only once (per a project).

### Windows machine

In CMD:

Create virtual enviroment
```cmd
py -m venv ENV_NAME
```
where `ENV_NAME` is your desired name for the newly created virtual environment, e. g. `venv`.
Perhaps, you will need to allow remote access in your firewall.

### Linux machine

In Terminal:

Create virtual enviroment
```cmd
virtualenv ENV_NAME
```

and allow remote access for desired `PORT_NUMBER` (e. g. 8080):
```bash
iptables -I INPUT -p tcp -m tcp --dport PORT_NUMBER -j ACCEPT
```

## Install dependencies
### Windows machine

In CMD:

1. Go to `sutazeStrom` directory
2. Activate your virtual environment:
```cmd
ENV_NAME\Scripts\activate
```
3. Install dependencies:
```cmd
pip install -r requirements.txt
```

### Linux machine

1. Login as root user

In Terminal:

2. Go to `sutazeStrom` directory
3. Activate your virtual environment:
```bash
source ENV_NAME/bin/activate
```
4. Install dependencies:
```cmd
pip install -r requirements.txt
```

## Base database creation

Make and then apply migrations. You can do it by typing:

```
python manage.py makemigrations competition
```
```
python manage.py migrate
```

to your CMD or Bash into `sutazeStrom` directory.


## Run server
Run server on your desired port:
```bash
python manage.py runserver 0.0.0.0:PORT_NUMBER
```

## Application access

After all that you can access to admin site by typing `localhost:PORT_NUMBER/admin` and to app by typing `localhost:PORT_NUMBER/index` (`localhost` can be substituted by an IP address of server e.g. `192.168.1.47`).

## Runtime and dependency updates

Use CPython 3.15 (tested with 3.15.2) and Django 6.1.3. These are the current
stable [Python](https://www.python.org/downloads/source/) and
[Django](https://www.djangoproject.com/download/) releases as of 2026-11-28.
The supported Python series is recorded in `.python-version`.

Create a fresh environment when switching Python versions:

```sh
python3.15 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

Direct dependencies live in `requirements.in`; `requirements.txt` pins their
complete dependency graph. Refresh the generated file with
[uv](https://docs.astral.sh/uv/):

```sh
uv pip compile --universal --python-version 3.15 requirements.in -o requirements.txt
```

Development tools are kept out of deployment installs. Install them with
`python -m pip install -r requirements-dev.txt`. After updating runtime pins,
refresh the development lock as well:

```sh
uv pip compile --universal --python-version 3.15 requirements-dev.in -o requirements-dev.txt
```

This repository keeps app migrations out of Git. Preserve the existing workflow:
run `python manage.py makemigrations --noinput` before `python manage.py migrate`.
Keep the deployment's existing migration files when updating an existing database.
CI generates migrations before exercising a fresh disposable database.

Secret files under `.secrets` still work. Environment variables can also supply
`DJANGO_SECRET_KEY` and `EMAIL_PASSWORD`. CI uses dummy values and the in-memory
email backend; it never needs deployment secrets.

Run isolated checks with `DJANGO_SETTINGS_MODULE=submitter.settings_ci`
(and the dummy secret environment variables shown in `.github/workflows/ci.yaml`
where required). This selects an in-memory SQLite database and in-memory email,
and collects static files under the system temporary directory:

```sh
export DJANGO_SETTINGS_MODULE=submitter.settings_ci
export DJANGO_SECRET_KEY=ci-only-not-for-deployment
export EMAIL_PASSWORD=ci-only-not-for-deployment
python manage.py check
python manage.py makemigrations --noinput
python manage.py migrate --noinput
python manage.py test --noinput
python manage.py collectstatic --noinput
```

The CI workflow installs the pinned dependencies and runs these checks on Python
3.15. Local validation covered clean per-project environments, migrations, tests,
and static collection.

The deployment image uses `python:3.15-trixie`. Daphne is pinned in the runtime
lock instead of installed separately without a version. Local validation includes
HTTP startup through Daphne. CI also builds the deployment image on Linux;
Docker is not installed on the local validation host.
