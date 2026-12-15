# Mamut&Lomihlav

Webová platforma na zabezpečenie chodu jednodňových súžaží organizovaných združením STROM.

## Requirements installation

 - Python 3.15
 - Django 6.1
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

For development tools, install `requirements-dev.txt`. After changing either
dependency input file, regenerate the corresponding locks with:

```sh
uv pip compile --universal --python-version 3.15 requirements.in -o requirements.txt
uv pip compile --universal --python-version 3.15 requirements-dev.in -o requirements-dev.txt
```

## Base database creation

Run `python manage.py migrate` from the `sutazeStrom` directory to apply the versioned migrations.


## Run server
Run server on your desired port:
```bash
python manage.py runserver 0.0.0.0:PORT_NUMBER
```

## Application access

After all that you can access to admin site by typing `localhost:PORT_NUMBER/admin` and to app by typing `localhost:PORT_NUMBER/index` (`localhost` can be substituted by an IP address of server e.g. `192.168.1.47`).

## Deployment

Django uses `submitter.settings` for local runs and deployments.
Local runs write email to `emails/` and use a development signing key by
default. Set `DJANGO_SECRET_KEY` in the environment to retain an existing key.
Deployed environments require that variable and load their public settings
from the YAML file mounted by strom-infra.

The versioned migration baseline matches the production SQLite schema and
replaces the five competition migrations recorded on STROM. A clean database
applies the baseline normally. For databases that are partway through the
legacy history, keep using their old migration files until they have all five
records before adopting this version. Back up the database before adoption.

Run **Deploy via strom-infra** on the branch that should publish the Docker
image to GHCR. A run on `master` also commits its source-SHA tag to the
infrastructure repository and dispatches deployment.
Set the `STROM_INFRA_DEPLOY_APP_CLIENT_ID` Actions variable and the
`STROM_INFRA_DEPLOY_APP_PRIVATE_KEY` Actions secret in this repository. Server
configuration, Django secrets, and first-cutover instructions are in
[strom-infra](https://github.com/ZdruzenieSTROM/strom-infra/blob/master/deploy/README.md).
