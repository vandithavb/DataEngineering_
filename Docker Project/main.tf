terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "4.51.0"
    }
  }
}

provider "google" {
  credentials = file(var.credentials)
  project     = var.project
  region      = var.region
}

# 1. Create a Google Cloud Storage Bucket
resource "google_storage_bucket" "taxi_data_lake" {
  name          = var.gcs_bucket_name
  location      = var.location
  force_destroy = true

  lifecycle_rule {
    condition {
      age = 1
    }
    action {
      type = "AbortIncompleteMultipartUpload"
    }
  }
}

# 2. Create a BigQuery Dataset
resource "google_bigquery_dataset" "taxi_dataset" {
  dataset_id = var.bq_dataset_name
  location   = var.location
}