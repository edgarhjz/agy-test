# Python Web App with Local Jenkins CI/CD

A FastAPI Python web application built, tested, and deployed by a local Dockerized Jenkins CI/CD server.

## Architecture

```text
GitHub (main)
   │
   ▼  (Checkout)
Jenkins Controller (Docker: jenkins-cicd on :8080)
   ├── Stage 1: Checkout (GitHub repo)
   ├── Stage 2: Lint & Test (docker build --target test -> ruff + pytest)
   ├── Stage 3: Build Docker Image (python-webapp:<BUILD_NUMBER>)
   ├── Stage 4: Deploy (docker run python-webapp on :8000, network: app-net)
   └── Stage 5: Verify Health (GET http://python-webapp:8000/health)
```

## Project Structure

- `app/main.py` — FastAPI application (`/`, `/health`, `/api/info`, `/api/greet/{name}`, `/docs`)
- `tests/test_main.py` — Pytest test suite
- `Dockerfile` — Multi-stage image (`base`, `test`, `runtime` running as non-root `appuser`)
- `Jenkinsfile` — Declarative Jenkins pipeline
- `jenkins/Dockerfile` — Custom Jenkins LTS image with Docker CLI, pre-installed plugins, and JCasC
- `jenkins/plugins.txt` — Pre-installed Jenkins plugins
- `jenkins/casc.yaml` — Jenkins Configuration as Code (disables setup wizard, configures admin user, seeds `python-webapp-deploy` job)
- `docker-compose.yml` — Runs the local Jenkins server container
- `.env.example` — Template for local Jenkins credentials and Docker socket GID

## Prerequisites

- Docker running locally (e.g., Colima or Docker Desktop)
- Git

## Quick Start

1. **Configure environment (optional):**

   ```bash
   cp .env.example .env
   ```

   On macOS with Colima, `/var/run/docker.sock` typically uses GID `991`. If your host Docker socket uses a different GID, update `DOCKER_GID` in `.env`:

   ```bash
   docker run --rm -v /var/run/docker.sock:/var/run/docker.sock alpine stat -c '%g' /var/run/docker.sock
   ```

2. **Start the local Jenkins CI/CD server:**

   ```bash
   docker compose up -d --build
   ```

3. **Open Jenkins UI:**

   - URL: `http://localhost:8080`
   - Default credentials: `admin` / `admin` (configured via `JENKINS_ADMIN_ID` and `JENKINS_ADMIN_PASSWORD`)

4. **Run the CI/CD Pipeline:**

   - Open the pre-configured **`python-webapp-deploy`** job in Jenkins and click **Build Now**.
   - Jenkins will pull from GitHub, run `ruff` and `pytest`, build the production container image, deploy `python-webapp`, and verify `http://python-webapp:8000/health`.

5. **Access the deployed Python Web App:**

   - Root: `http://localhost:8000/`
   - Health check: `http://localhost:8000/health`
   - System info: `http://localhost:8000/api/info`
   - Swagger UI: `http://localhost:8000/docs`
