output "cloud_run_url" {
  description = "Public URL for the Cloud Run service"
  value       = google_cloud_run_service.app.status[0].url
}

output "service_account_email" {
  description = "Service account used by the Cloud Run service"
  value       = google_service_account.app.email
}
