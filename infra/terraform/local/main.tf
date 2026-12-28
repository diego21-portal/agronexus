terraform {
  required_version = ">= 1.6"
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.38"
    }
  }
}
provider "kubernetes" {
  config_path    = pathexpand("~/.kube/config")
  config_context = "kind-agronexus"
}
resource "kubernetes_namespace_v1" "agronexus" {
  metadata {
    name = "agronexus"
  }
}
