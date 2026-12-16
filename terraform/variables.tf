variable "project_id" {
  description = "Google Cloud project ID"
  type        = string
}

variable "region" {
  description = "Google Cloud deployment region"
  type        = string
  default     = "asia-south1"
}

variable "artifact_registry_repository" {
  description = "Artifact Registry repository name"
  type        = string
  default     = "ml-api-repo"
}

variable "gcs_bucket_name" {
  description = "Globally unique bucket name for ML model storage"
  type        = string
}

variable "service_name" {
  description = "Cloud Run service name"
  type        = string
  default     = "house-price-api"
}

variable "allow_public_access" {
  description = "Whether Cloud Run allows unauthenticated public access"
  type        = bool
  default     = false
}

variable "container_image" {
  description = "Artifact Registry image URI for the ML API"
  type        = string
}
