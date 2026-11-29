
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