# Python Project 2

This repository contains a simple Python application packaged with Docker. The project demonstrates how to structure a Python codebase, run the application inside a Docker container, and manage the development workflow.

## Features

- **Python 3.11** application entry point in `src/main.py`
- **Dockerfile** for containerizing the app
- **docker-run.sh** script to build and run the container locally
- `.gitignore` configured for typical Python and Docker artifacts

## Getting Started

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Python_project2
   ```
2. **Build the Docker image**:
   ```bash
   docker build -t python-project2 .
   ```
3. **Run the container**:
   ```bash
   ./boot/docker-run.sh
   ```
   This script builds the image (if not already built) and starts the container, executing `src/main.py`.

## Development

- Install dependencies (if any) using `pip install -r requirements.txt`.
- Run the Python script directly for rapid iteration:
  ```bash
  python src/main.py
  ```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
