variable "project_id" {
  description = "Google Cloud project ID"
  type        = string
}

variable "region" {
  description = "Google Cloud region for Cloud Run and SQL"
  type        = string
  default     = "us-central1"
}

variable "service_name" {
  description = "Cloud Run service name"
  type        = string
  default     = "student-management-service"
}

variable "db_password" {
  description = "Root password for the Cloud SQL instance"
  type        = string
  sensitive   = true
}
