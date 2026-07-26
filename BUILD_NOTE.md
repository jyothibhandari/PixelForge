# PixelForge Build Notes

## Project Goal

Develop a production-inspired AI image generation platform that promotes responsible AI usage through prompt moderation, provenance tracking, budget management, and automated deployment.

The project demonstrates modern backend development, containerization, monitoring, and Continuous Integration/Continuous Deployment (CI/CD) practices.

---

# Engineering Decisions

## FastAPI Backend

FastAPI was selected because it provides:

- High-performance asynchronous request handling
- Automatic OpenAPI (Swagger) documentation
- Strong data validation using Pydantic
- Easy integration with Docker and containerized deployments

---

## Streamlit Frontend

Streamlit was chosen to rapidly develop an interactive user interface for AI-powered image generation.

Advantages include:

- Simple Python-based UI development
- Fast prototyping
- Easy integration with REST APIs
- Minimal frontend complexity

---

## SQLite Database

SQLite was selected for this project because it is lightweight, requires no separate database server, and is suitable for a capstone application.

The database stores:

- Prompt history
- Generated image information
- Style preset selection
- Budget records
- Moderation results
- Image paths
- Timestamps

This provides a complete audit trail for generated content.

---

## Prompt Moderation

A moderation layer is executed before every image generation request.

Pipeline:

```
User Prompt
      │
      ▼
Prompt Moderation
      │
 ┌────┴────┐
 │         │
 ▼         ▼
Allowed  Blocked
 │
 ▼
Image Generation
```

This design prevents inappropriate prompts from consuming AI generation resources and helps enforce responsible AI usage.

---

## Budget Management

Each image generation request has an estimated cost based on:

- Model
- Image Size
- Quality

Example:

| Model | Size | Quality | Estimated Cost |
|--------|------|----------|----------------|
| gpt-image-1 | 1024×1024 | Standard | $0.04 |

Monthly spending is tracked for each brand.

When the configured budget limit is exceeded, further requests are rejected.

---

## Watermarking Strategy

Every successfully generated image receives a visible watermark using the Pillow (PIL) library.

Watermark:

```
PixelForge AI
```

This provides provenance by identifying AI-generated content before the image is stored.

---

## Docker Containerization

The application is containerized using Docker.

Docker Compose is used to manage multiple services, including:

- FastAPI Backend
- Streamlit Frontend
- Prometheus
- Grafana

Containerization provides:

- Consistent development and deployment environments
- Simplified dependency management
- Easy deployment to the Hostinger VPS

---

## Monitoring

Prometheus collects application metrics exposed by the FastAPI backend.

Grafana visualizes these metrics through dashboards.

Tracked metrics include:

- Image generation requests
- Prompt moderation events
- API latency
- Budget usage

---

# Testing Strategy

Automated testing is implemented using Pytest.

The test suite validates:

### Prompt Moderation

- Safe prompts are accepted.
- Unsafe prompts are rejected.

### Budget Management

- Budget calculations are accurate.
- Spending limits are correctly enforced.

### Watermarking

- Generated images receive the required watermark.

### Gallery Features

- Generated image records are stored and retrieved correctly.

---

# Deployment Strategy

The application is deployed on a Hostinger VPS.

Deployment components include:

- Docker
- Docker Compose
- GitHub Actions
- SSH-based deployment

The CI/CD pipeline performs the following steps:

1. Checkout the latest source code.
2. Configure Python 3.14.
3. Install project dependencies.
4. Execute automated tests.
5. Verify the Docker build.
6. Connect securely to the Hostinger VPS using SSH.
7. Update the application source code.
8. Rebuild and restart Docker containers.
9. Remove unused Docker images.

This enables automatic deployment whenever changes are pushed to the `main` branch.

---

# Project Outcome

PixelForge demonstrates the implementation of:

- AI image generation
- Prompt moderation
- Budget management
- Provenance through watermarking
- RESTful API development with FastAPI
- Interactive frontend development using Streamlit
- SQLite database integration
- Docker containerization
- Application monitoring with Prometheus and Grafana
- Automated CI/CD using GitHub Actions
- Deployment to a Hostinger VPS