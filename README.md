# Basufka

> Another attempt at reincarnation of Polish bassplayer's portal.

Basufka is a web portal project built with Django. Its goal is to create a place for the Polish bass guitar community — bringing together bass players, enthusiasts, and people interested in bass-related topics.

The project is currently under active development.

## Technology Stack

- **Python** — application programming language
- **Django** — web framework
- **PostgreSQL** — relational database
- **Redis** — caching
- **Gunicorn** — production WSGI server
- **Docker** — application containerization
- **Docker Compose** — development and production environment orchestration
- **GitHub Actions** — continuous integration

## Project Structure

The project uses separate configuration files for development and production environments.

- `compose.yaml` — shared services and configuration
- `compose.dev.yaml` — development environment
- `compose.prod.yaml` — production environment
- `Dockerfile` — application image definition
- `src/` — Django application source code

## Development Setup

### Requirements

- Docker Engine
- Docker Compose
- Git
- Python 3

### Clone the repository

```bash
git clone https://github.com/Jacek-Kapral/basufka.git
cd basufka
```

### Configuration

Create the local development environment file:

```bash
cp .env.example .env
```

The `.env` file contains non-sensitive configuration, such as database connection settings and allowed hosts.

Secrets are stored separately in a local `.SECRETS` file. This file is excluded from version control and should never be committed.

Generate the development and production secrets:

```bash
(
    umask 077

    python3 - <<'PY'
from pathlib import Path
import secrets

path = Path(".SECRETS")

if path.exists():
    raise SystemExit(".SECRETS already exists. Refusing to overwrite it.")

entries = {
    "DEV_DJANGO_SECRET_KEY": secrets.token_urlsafe(64),
    "DEV_POSTGRES_PASSWORD": secrets.token_urlsafe(64),
    "PROD_DJANGO_SECRET_KEY": secrets.token_urlsafe(64),
    "PROD_POSTGRES_PASSWORD": secrets.token_urlsafe(64),
}

path.write_text(
    "".join(f"{key}={value}\n" for key, value in entries.items()),
    encoding="utf-8",
)
path.chmod(0o600)

print("Created .SECRETS with restricted file permissions.")
PY
)
```

The generated values are written directly to `.SECRETS` and are not printed to the terminal.

The file contains separate credentials for each environment:

| Variable | Purpose |
|---|---|
| `DEV_DJANGO_SECRET_KEY` | Django development secret key |
| `DEV_POSTGRES_PASSWORD` | Development database password |
| `PROD_DJANGO_SECRET_KEY` | Django production secret key |
| `PROD_POSTGRES_PASSWORD` | Production database password |

Keep `.SECRETS` private and preserve it between restarts. Replacing these values on an existing installation may require updating the corresponding credentials in the services using them.

### Running the application

Build and start the development environment:

```bash
sudo docker compose \
  -p basufka \
  --env-file .env \
  --env-file .SECRETS \
  -f compose.yaml \
  -f compose.dev.yaml \
  up --build -d
```

Run database migrations:

```bash
sudo docker compose \
  -p basufka \
  --env-file .env \
  --env-file .SECRETS \
  -f compose.yaml \
  -f compose.dev.yaml \
  exec web python manage.py migrate
```

The development server should now be available at:

http://localhost:8000/

### Stopping the application

```bash
sudo docker compose \
  -p basufka \
  --env-file .env \
  --env-file .SECRETS \
  -f compose.yaml \
  -f compose.dev.yaml \
  down
```

This stops and removes the development containers and network. The database volume is preserved.

## Production Configuration

The project includes a separate production Compose configuration using Gunicorn and production-specific Django settings.

Production configuration uses:

- `.env.prod` — non-sensitive production configuration
- `.SECRETS` — production secrets (`PROD_DJANGO_SECRET_KEY` and `PROD_POSTGRES_PASSWORD`)
- `compose.prod.yaml` — production service configuration

Production uses a separate Compose project name (`basufka-prod`) to keep its containers and database volume isolated from the development environment.

Production deployment instructions will be documented alongside the deployment infrastructure.

## Health Checks

The application provides two health check endpoints:

- `/health/live/` — checks whether the Django application is responding. Returns HTTP `200 OK` when the application is alive.
- `/health/ready/` — checks whether the application dependencies are available:
  - PostgreSQL database connection
  - Redis cache

The readiness endpoint returns:

- HTTP `200 OK` when all dependencies are available.
- HTTP `503 Service Unavailable` when at least one dependency is unavailable.

Docker Compose uses the liveness endpoint for the web container health check. This keeps application availability checks independent of database and cache availability.

## Running tests

Run the Django test suite:

```bash
sudo docker compose \
  -p basufka \
  --env-file .env \
  --env-file .SECRETS \
  -f compose.yaml \
  -f compose.dev.yaml \
  exec web python manage.py test
```

The test suite includes checks for:

- Application liveness
- Successful readiness checks
- Database connection failure
- Cache availability failure

Dependency failures are simulated using Python mocks, so tests do not require stopping PostgreSQL or Redis.

## Development Status

The initial infrastructure is in place:

- Django project configuration
- PostgreSQL database integration
- Redis cache integration
- Docker-based development environment
- Separate production configuration using Gunicorn
- Environment-based configuration and secret management
- Application liveness and readiness checks
- Automated checks using GitHub Actions

Application features and infrastructure are being developed incrementally.

## License

This project is licensed under the BSD 3-Clause License.

See the `LICENSE` file for the full license text.
