# HawkBot

A Discord bot that records voice and text activity on a server, with a Django admin to browse it.

HawkBot listens to Discord gateway events with [discord.py](https://discordpy.readthedocs.io/) and writes them to PostgreSQL through the Django ORM. The same Django project serves an admin site with a small dashboard that ranks members by time spent in voice channels.

![Admin dashboard with sample data](docs/admin-dashboard.png)

## What it tracks

- **Voice sessions**: join, leave and channel switches, stored as sessions with a start and end time. Time spent in the server's AFK channel is left out of the dashboard totals.
- **Messages**: author, channel, timestamp and message content for messages in server text channels. Bots and direct messages are ignored.
- **Servers and channels**: registered automatically when the bot starts.

## Architecture

```
Discord gateway ──▶ bot (discord.py) ──▶ PostgreSQL ◀── web (Django admin, gunicorn) ◀── nginx ◀── browser
```

| Service | What it runs |
|---------|--------------|
| `bot`   | `src/run.py`: the Discord client, writing through the services in `src/tracker/services` |
| `web`   | Django + gunicorn: migrations, admin site and the `/admin/dashboard/` view |
| `nginx` | Reverse proxy in front of `web`; serves static files |
| `db`    | PostgreSQL 16, reachable only inside the Compose network |

The bot and the admin share one Django project (`src/hawkbot`) and one app (`src/tracker`), so the models and migrations live in a single place.

## Quick start (Docker)

You need Docker with Compose and a Discord bot token ([create an application](https://discord.com/developers/applications), add a bot, and enable **Message Content Intent** under *Bot → Privileged Gateway Intents*).

```bash
cp .env.example .env    # then set DISCORD_TOKEN, SECRET_KEY and DATABASE_PASSWORD
docker compose up --build -d
docker compose exec web python manage.py createsuperuser
```

Open <http://localhost:8080/admin/> and sign in. Invite the bot to your server with the `bot` scope and the *View Channels* and *Read Message History* permissions.

## Running locally

Requires Python 3.12 and a PostgreSQL database.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements/requirements-dev.txt
cp .env.example .env    # point DATABASE_* at your local database

cd src
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver    # admin at http://localhost:8000/admin/
python run.py                 # the bot, in a second terminal
```

Settings are read from the environment; a `.env` file at the repository root is loaded automatically.

## Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `DISCORD_TOKEN` | yes (bot) | | Bot token from the Discord Developer Portal |
| `SECRET_KEY` | yes | | Django secret key |
| `DEBUG` | no | `False` | `true`/`1`/`yes` enables Django debug mode |
| `ALLOWED_HOSTS` | no | `localhost,127.0.0.1` | Comma-separated host names Django will serve |
| `DATABASE_NAME` | yes | | PostgreSQL database name |
| `DATABASE_USER` | yes | | PostgreSQL user |
| `DATABASE_PASSWORD` | yes | | PostgreSQL password (also used to initialise the Compose database) |
| `DATABASE_HOSTNAME` | yes | | Database host (Compose sets it to `db`) |
| `DATABASE_PORT` | yes | | Database port (Compose sets it to `5432`) |
| `DJANGO_LOG_LEVEL` | no | `INFO` | Log level for Django's logger |
| `HTTP_PORT` | no | `8080` | Host port nginx is published on (Compose only) |

## Development

```bash
black --check . && isort --check-only .
cd src && python manage.py test    # needs the DATABASE_* variables
```

CI runs the same checks and the test suite against PostgreSQL on every push and pull request.

## Privacy

HawkBot stores the **content of every message** it can read, along with user names and activity times. That is personal data:

- It needs Discord's privileged *Message Content* intent.
- Under the GDPR and similar laws, only run it on servers whose members know their messages and voice activity are being recorded, and keep the data no longer than you need it.
- Anyone with access to the admin site can read the stored messages; give admin accounts accordingly.

If you only need activity statistics, drop the `message_content` field and the `message_content` intent.

## License

[MIT](LICENSE)

## Contact

Alejandro Rodríguez · [alerodrom.es](https://alerodrom.es)
