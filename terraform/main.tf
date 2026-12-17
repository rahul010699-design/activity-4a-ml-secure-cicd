# Enable required Google Cloud APIs
resource "google_project_service" "required_apis" {
  for_each = toset([
    "artifactregistry.googleapis.com",
    "cloudbuild.googleapis.com",
    "run.googleapis.com",
    "storage.googleapis.com",
    "iam.googleapis.com",
    "monitoring.googleapis.com"
  ])

  project            = var.project_id
  service            = each.value
  disable_on_destroy = false
}

# Artifact Registry Docker repository
resource "google_artifact_registry_repository" "ml_repository" {
  project       = var.project_id
  location      = var.region
  repository_id = var.artifact_registry_repository
  description   = "Docker images for the secure ML API"
  format        = "DOCKER"

  depends_on = [google_project_service.required_apis]
}

# Versioned Cloud Storage bucket for ML models
resource "google_storage_bucket" "model_bucket" {
  project                     = var.project_id
  name                        = var.gcs_bucket_name
  location                    = var.region
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy               = false
  versioning {
    enabled = true
  }

  depends_on = [google_project_service.required_apis]
}

# Dedicated Cloud Run runtime service account
resource "google_service_account" "cloud_run" {
  project      = var.project_id
  account_id   = "house-price-api-sa"
  display_name = "House Price API Cloud Run Service Account"

  depends_on = [google_project_service.required_apis]
}

# Allow the application to read model objects only
resource "google_storage_bucket_iam_member" "model_reader" {
  bucket = google_storage_bucket.model_bucket.name
  role   = "roles/storage.objectViewer"
  member = "serviceAccount:${google_service_account.cloud_run.email}"
}

# Cloud Run service
resource "google_cloud_run_v2_service" "ml_api" {
  project  = var.project_id
  name     = var.service_name
  location = var.region

  deletion_protection = true

  template {
    service_account = google_service_account.cloud_run.email

    containers {
      image = var.container_image
      ports {
        container_port = 8080
      }

      resources {
        limits = {
          cpu    = "1"
          memory = "512Mi"
        }
      }
    }
  }

  depends_on = [
    google_project_service.required_apis,
    google_storage_bucket_iam_member.model_reader
  ]
}

# Grant unauthenticated access only when explicitly enabled.
resource "google_cloud_run_v2_service_iam_member" "public_access" {
  count    = var.allow_public_access ? 1 : 0
  project  = var.project_id
  location = google_cloud_run_v2_service.ml_api.location
  name     = google_cloud_run_v2_service.ml_api.name
  role     = "roles/run.invoker"
  member   = "allUsers"
}




