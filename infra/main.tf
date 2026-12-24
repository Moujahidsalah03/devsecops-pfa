terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

variable "image" { type = string }
variable "db_password" {
  type      = string
  sensitive = true
}

resource "docker_network" "net" { name = "staging" }

resource "docker_container" "db" {
  name  = "db"
  image = "postgres:16-alpine@sha256:e7642ac3e515e24afb33f63eb6a21f3326e4c0ae6110129f5ef206ee48502c93"
  env   = ["POSTGRES_PASSWORD=${var.db_password}"]
  networks_advanced { name = docker_network.net.name }
}

resource "docker_container" "app" {
  name       = "app"
  image      = var.image
  env        = ["DATABASE_URL=postgresql://postgres:${var.db_password}@db:5432/postgres"]
  depends_on = [docker_container.db]
  networks_advanced { name = docker_network.net.name }
  ports {
    internal = 8000
    external = 8000
    ip       = "127.0.0.1"
  }
}
