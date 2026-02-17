# WinWin Travel DevOps Task

This repository contains the completed mandatory track. The solution is fully containerized and optimized for modern development environments, including Apple Silicon (M1/M2/M3).

## Overview
The project sets up a microservice architecture consisting of a Python-based backend and an Nginx reverse proxy, managed by Docker Compose and a Makefile for automation.

### Key Features
- **Custom Python App**: A lightweight asynchronous server built with Python 3.11-alpine. Developed specifically to ensure native **ARM64** support and reliable healthcheck responses.
- **Nginx Reverse Proxy**:
  - **Rate Limiting**: Restricts requests to 10 req/sec per IP, returning a proper `429 Too Many Requests` status.
  - **Request Tracking**: Automatically generates or passes through a unique `X-Request-ID` for every request.
- **IaC**:
  - Full environment variable support via `.env`.
  - Docker Healthchecks implemented for both services to ensure system stability.
  - Zero-config deployment using `Makefile`.

## Prerequisites
- Docker Desktop (ensure it's running)
- `make` utility

## Quick Start

1. **Clone the repository:**
   ```bash
   git clone <your-repo-link>
   cd winwin-task