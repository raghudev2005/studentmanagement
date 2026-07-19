provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_service_account" "app" {
  account_id   = "student-management-sa"
  display_name = "Student Management service account"
}

resource "google_cloud_run_service" "app" {
  name     = var.service_name
  location = var.region

  template {
    spec {
      service_account_name = google_service_account.app.email
      containers {
        image = "gcr.io/${var.project_id}/${var.service_name}:latest"
        ports {
          container_port = 8000
        }
      }
    }
  }

  traffic {
    percent         = 100
    latest_revision = true
  }
}

resource "google_cloud_run_service_iam_member" "invoker" {
  service = google_cloud_run_service.app.name
  location = google_cloud_run_service.app.location
  role    = "roles/run.invoker"
  member  = "allUsers"
}

resource "google_sql_database_instance" "student_db" {
  name             = "student-management-db"
  database_version = "MYSQL_8_0"

  settings {
    tier = "db-f1-micro"
    ip_configuration {
      ipv4_enabled = true
    }
  }

  root_password = var.db_password
}

resource "google_sql_database" "student_management" {
  name     = "student_management"
  instance = google_sql_database_instance.student_db.name
}
