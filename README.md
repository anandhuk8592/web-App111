# Automated CI/CD Pipeline & Infrastructure Monitoring Stack (Flask + Docker + Jenkins + Prometheus + Grafana)

An end-to-end DevOps deployment and observability project running on an **AWS EC2 (RHEL)** instance. It automates building and deploying a containerized Python Flask application via **Jenkins** and **Docker Hub**, routes traffic through **Nginx**, and monitors host performance using **Prometheus**, **Node Exporter**, and **Grafana**.

## Architecture Overview

- **Source & CI/CD:** GitHub repository triggers **Jenkins** via webhook on code pushes. Jenkins builds the Docker image, pushes it to Docker Hub (`anandhuk1902/my-flask-app`), and deploys the updated container.
- **Application & Reverse Proxy:** Python Flask app served via Gunicorn inside a Docker container, exposed cleanly through **Nginx** on EC2.
- **Monitoring Stack (`monitoring` Docker network):**
  - **Node Exporter** exposes host-level OS metrics (`CPU`, `Memory`, `Swap`, `Disk`, `Network`) on port `9100`.
  - **Prometheus** scrapes metrics from Node Exporter and exposes time-series data on port `9090`.
  - **Grafana** connects to Prometheus (`http://prometheus:9090`) and visualizes real-time metrics using **Node Exporter Full (ID: 1860)** with auto-refresh enabled.

## Tech Stack

- **Cloud & OS:** AWS EC2, Red Hat Enterprise Linux (RHEL)
- **CI/CD & Containers:** Jenkins, Git, GitHub Webhooks, Docker, Docker Hub
- **Web Server:** Nginx (Reverse Proxy), Python Flask, Gunicorn
- **Monitoring:** Prometheus, Node Exporter, Grafana

## Project Structure

```text
flask-cicd-app/
├── app.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
├── nginx/
│   └── default.conf
├── prometheus/
│   └── prometheus.yml
└── README.md
