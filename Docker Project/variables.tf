variable "credentials" {
  description = "My Credentials"
  default     = "my-creds.json"
  # This matches the name of your uploaded JSON key
}

variable "project" {
  description = "Project"
  default     = "excellent-nexus-430520-m7"
}

variable "region" {
  description = "Region"
  default     = "us-central1"
}

variable "location" {
  description = "Project Location"
  default     = "US"
}

variable "bq_dataset_name" {
  description = "My BigQuery Dataset Name"
  default     = "ny_taxi_data"
}

variable "gcs_bucket_name" {
  description = "My Storage Bucket Name"
  default     = "excellent-nexus-taxi-bucket"
}

variable "gcs_storage_class" {
  description = "Bucket Storage Class"
  default     = "STANDARD"
}