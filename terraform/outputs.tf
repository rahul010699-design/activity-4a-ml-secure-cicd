output "artifact_registry_repository" {
  description = "Artifact Registry repository name"
  value       = google_artifact_registry_repository.ml_repository.name
}

output "model_bucket_name" {
  description = "Cloud Storage bucket for model artifacts"
  value       = google_storage_bucket.model_bucket.name
}

output "cloud_run_service_account" {
  description = "Cloud Run runtime service account email"
  value       = google_service_account.cloud_run.email
}

output "cloud_run_service_name" {
  description = "Cloud Run service name"
  value       = google_cloud_run_v2_service.ml_api.name
}

output "cloud_run_service_uri" {
  description = "Cloud Run service URL"
  value       = google_cloud_run_v2_service.ml_api.uri
}
