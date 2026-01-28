# DevOps Journey: Python Hello World

This project demonstrates a complete DevOps pipeline for a Python application, from a simple script to automated deployment.

## Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.
- [Git](https://git-scm.com/) installed.
- Github Account.

## Project Structure
```
.
├── app/
│   ├── app.py              # Flask Application
│   ├── Dockerfile          # Docker Build Instructions
│   └── requirements.txt    # Python Dependencies
├── .github/workflows/
│   └── ci.yml              # CI/CD Pipeline
├── docker-compose.yml      # Local Orchestration
└── README.md               # Documentation
```

## Step 1: Run the Application Locally (Python)
If you have Python installed, you can run the app directly:
1.  Install dependencies:
    ```bash
    pip install -r app/requirements.txt
    ```
2.  Run the app:
    ```bash
    python app/app.py
    ```
3.  Visit `http://localhost:5000` in your browser.

## Step 2: Run with Docker (Containerization)
Build and run the application in a container, isolating dependencies.

### Option A: Using Docker Build & Run
1.  **Build the image**:
    ```bash
    docker build -t devops-hello-world ./app
    ```
2.  **Run the container**:
    ```bash
    docker run -p 5000:5000 devops-hello-world
    ```

### Option B: Using Docker Compose (Recommended)
1.  **Start the service**:
    ```bash
    docker compose up --build
    ```
2.  **Stop the service**:
    ```bash
    docker compose down
    ```

## Step 3: CI/CD Pipeline (GitHub Actions)
The project includes a GitHub Actions workflow (`.github/workflows/ci.yml`) that automatically:
1.  Lints the code.
2.  Builds the Docker image.
3.  Pushes it to Docker Hub (on push to `main`).

### Setup Instructions
1.  **Create a Repository on GitHub** and push this code.
2.  **Set Secrets**: Go to your GitHub Repository -> Settings -> Secrets and variables -> Actions -> New repository secret.
    - `DOCKER_USERNAME`: Your Docker Hub username.
    - `DOCKER_PASSWORD`: Your Docker Hub Access Token (or password).
3.  **Trigger**: Push a change to `main` to trigger the pipeline.
