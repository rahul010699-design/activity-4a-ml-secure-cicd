
# Cloud Monitoring Dashboard
resource "google_monitoring_dashboard" "ml_api_dashboard" {
  project = var.project_id

  dashboard_json = jsonencode({
    displayName = "House Price ML API Dashboard"

    gridLayout = {
      columns = "2"

      widgets = [
        {
          title = "Cloud Run Request Count"

          xyChart = {
            dataSets = [{
              timeSeriesQuery = {
                timeSeriesFilter = {
                  filter = "resource.type = \"cloud_run_revision\" AND resource.labels.service_name = \"${var.service_name}\" AND metric.type = \"run.googleapis.com/request_count\""

                  aggregation = {
                    alignmentPeriod  = "60s"
                    perSeriesAligner = "ALIGN_RATE"
                  }
                }
              }
            }]
          }
        },
        {
          title = "Cloud Run Request Latency"

          xyChart = {
            dataSets = [{
              timeSeriesQuery = {
                timeSeriesFilter = {
                  filter = "resource.type = \"cloud_run_revision\" AND resource.labels.service_name = \"${var.service_name}\" AND metric.type = \"run.googleapis.com/request_latencies\""

                  aggregation = {
                    alignmentPeriod  = "60s"
                    perSeriesAligner = "ALIGN_DELTA"
                  }
                }
              }
            }]
          }
        }
      ]
    }
  })

  depends_on = [google_project_service.required_apis]
}

# Alert when Cloud Run HTTP 5xx error rate exceeds threshold
resource "google_monitoring_alert_policy" "ml_api_5xx_alert" {
  project      = var.project_id
  display_name = "House Price ML API - High 5xx Error Rate"
  combiner     = "OR"
  enabled      = true

  conditions {
    display_name = "Cloud Run 5xx error rate"

    condition_threshold {
      filter = "resource.type = \"cloud_run_revision\" AND resource.labels.service_name = \"${var.service_name}\" AND metric.type = \"run.googleapis.com/request_count\" AND metric.labels.response_code_class = \"5xx\""

      comparison      = "COMPARISON_GT"
      threshold_value = 0.1
      duration        = "300s"

      aggregations {
        alignment_period   = "60s"
        per_series_aligner = "ALIGN_RATE"
      }

      trigger {
        count = 1
      }
    }
  }

  documentation {
    content = "The House Price ML API has exceeded the configured HTTP 5xx error-rate threshold. Investigate the Cloud Run revision and application logs."
  }

  depends_on = [google_project_service.required_apis]
}
