# Student Management Project

This repository contains a sample student management system built with:

- Angular frontend (`frontend/`)
- Python backend with FastAPI (`backend/`)
- GitHub Actions CI configuration (`.github/workflows/ci.yml`)
- Terraform infrastructure for Google Cloud Platform (`infra/`)

The project demonstrates a simple full-stack application with student CRUD operations, local development support, and infrastructure-as-code for deployment.

## Structure

- `frontend/` - Angular application that consumes the backend API.
- `backend/` - FastAPI backend providing student management endpoints.
- `infra/` - Terraform configuration to provision GCP resources.
- `.github/workflows/ci.yml` - CI pipeline for tests and build verification.

## Getting Started

### Backend

1. Create a Python virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r backend/requirements.txt
   ```
2. Run the backend:
   ```powershell
   uvicorn backend.app:app --reload --host 0.0.0.0 --port 8000
   ```
3. Open `http://localhost:8000/docs` to view the API documentation.

### Frontend

1. Install frontend dependencies:
   ```powershell
   cd frontend
   npm install
   ```
2. Start the development server:
   ```powershell
   npm start
   ```
3. Open `http://localhost:4200`.

### Terraform

1. Install Terraform 1.4+.
2. Configure GCP credentials using `gcloud auth application-default login` or set `GOOGLE_APPLICATION_CREDENTIALS`.
3. Initialize and apply:
   ```powershell
   cd infra
   terraform init
   terraform apply
   ```

## CI

The repository includes a GitHub Actions workflow that runs backend tests and verifies the Angular build.
