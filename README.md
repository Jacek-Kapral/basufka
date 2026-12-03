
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

### Configuration

Clone the repository:

```bash
git clone https://github.com/Jacek-Kapral/basufka-v0.01.git
cd basufka-v0.01
```

Create a local environment file:

```bash
cp .env.example .env
```

Edit `.env` and set your own Django secret key and PostgreSQL password.

### Running the application

Build and start the development environment:

```bash
sudo docker compose -f compose.yaml -f compose.dev.yaml up --build -d
```

Run database migrations:

```bash
sudo docker compose -f compose.yaml -f compose.dev.yaml exec web python manage.py migrate
```

The development server should now be available at:

http://localhost:8000/

### Stopping the application

```bash
sudo docker compose -f compose.yaml -f compose.dev.yaml down
```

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

### Running tests

Run the Django test suite:

```bash
sudo docker compose -f compose.yaml -f compose.dev.yaml exec web python manage.py test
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
- Automated checks using GitHub Actions

Application features are being developed incrementally.

## License

This project is licensed under the BSD 3-Clause License.
See the `LICENSE` file for the full license text.