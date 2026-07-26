# PixelForge 🎨

**PixelForge** is a moderated, provenance-aware AI creative studio that enables users to generate and edit AI images while enforcing responsible AI practices.

The application provides AI image generation, image editing (inpainting), prompt moderation, budget management, watermarking, style presets, and monitoring through an intuitive Streamlit interface powered by a FastAPI backend.

---

# Features

## 🎨 AI Image Generation

Generate AI images using natural language prompts.

Users can specify:

- Prompt
- Negative Prompt
- Style Preset
- Brand Identifier

The backend processes the request and generates AI images using the configured image generation model.

---

## 🛡 Prompt Moderation

Every prompt is validated before image generation.

```
User Prompt
      │
      ▼
Moderation Check
      │
 ┌────┴────┐
 │         │
 ▼         ▼
Allowed  Blocked
 │         │
 ▼         ▼
Generate  Return Error
```

Unsafe prompts are rejected before reaching the image generation service.

---

## 🖌 AI Image Editing (Inpainting)

Users can:

- Upload an image
- Upload a mask
- Describe the region to edit

Example:

```
Replace the background with a tropical beach.
```

Editing pipeline:

```
Upload Image
      │
      ▼
Moderation
      │
      ▼
Image Editing
      │
      ▼
Watermark
      │
      ▼
Storage
```

---

## 🏷 Watermarking

Every generated image receives the visible watermark:

```
PixelForge AI
```

This provides provenance by clearly identifying AI-generated content.

---

## 🎭 Style Presets

PixelForge includes reusable prompt templates such as:

- Cinematic
- Product Photography
- Anime

Each preset automatically applies:

- Prompt enhancement
- Negative prompts
- Image quality settings

---

## 💰 Budget Management

Each generated image has an estimated generation cost.

Example:

| Model | Size | Quality | Estimated Cost |
|--------|------|----------|----------------|
| gpt-image-1 | 1024×1024 | Standard | $0.04 |

Each brand has a configurable monthly budget.

When the budget is exceeded, the API returns:

```
HTTP 429 Too Many Requests
```

---

## 📊 Monitoring

Application metrics are exposed through Prometheus and visualized using Grafana.

Tracked metrics include:

- Total image generations
- Prompt moderation events
- Request latency
- Budget usage

---

# Project Architecture

```
                    Streamlit Frontend
                           │
                           ▼
                    FastAPI Backend
                           │
      ┌──────────────┬───────────────┐
      │              │               │
      ▼              ▼               ▼
 Moderation      Budget Control   Style Presets
      │
      ▼
 Image Generation / Editing
      │
      ▼
 Watermark Service
      │
      ▼
 SQLite Database
      │
      ▼
 Prometheus Metrics
      │
      ▼
 Grafana Dashboard
```

---

# Technology Stack

## Backend

- FastAPI
- SQLAlchemy
- Pydantic

## Frontend

- Streamlit

## Database

- SQLite

## AI Services

- Image Generation API
- Moderation API

## Monitoring

- Prometheus
- Grafana

## DevOps

- Docker
- Docker Compose
- GitHub Actions
- Hostinger VPS

---

# Project Structure

```
PixelForge/
│
├── backend/
├── frontend/
├── tests/
├── uploads/
├── monitoring/
├── prometheus/
├── .github/
│   └── workflows/
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/<your-github-username>/PixelForge.git

cd PixelForge
```

---

## Create a Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

Example:

```env
OPENAI_API_KEY=your_api_key
DATABASE_URL=sqlite:///./pixelforge.db
MONTHLY_BUDGET=25
PIXELFORGE_API_URL=http://backend:8000
```

---

# Running the Application

## Start the Backend

```bash
uvicorn backend.main:app --reload
```

FastAPI:

```
http://localhost:8000
```

API Documentation:

```
http://localhost:8000/docs
```

---

## Start the Frontend

```bash
streamlit run frontend/app.py
```

Application:

```
http://localhost:8501
```

---

# Running Tests

Run the automated test suite:

```bash
pytest
```

---

# Docker Deployment

Build and start all services:

```bash
docker compose up --build
```

Run in detached mode:

```bash
docker compose up -d --build
```

---

# Available Services

| Service | URL |
|----------|-----|
| FastAPI | http://localhost:8000 |
| Streamlit | http://localhost:8501 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

---

# Monitoring

Prometheus metrics endpoint:

```
http://localhost:8000/metrics
```

The monitoring system tracks:

- Image generation requests
- Prompt moderation events
- Budget consumption
- API request latency

---

# CI/CD Pipeline

The project uses **GitHub Actions** to automate Continuous Integration and Continuous Deployment.

The pipeline performs the following steps:

1. Checks out the latest source code.
2. Sets up Python 3.14.
3. Installs project dependencies.
4. Executes automated tests using Pytest.
5. Verifies the Docker build.
6. Connects securely to the Hostinger VPS using SSH.
7. Updates the application source code.
8. Rebuilds and restarts Docker containers using Docker Compose.
9. Removes unused Docker images.

Every successful push to the **main** branch automatically deploys the latest version of PixelForge to the Hostinger VPS.

---

# Deployment

PixelForge is deployed on a **Hostinger VPS** using Docker Compose.

The deployment environment consists of:

- FastAPI Backend
- Streamlit Frontend
- SQLite Database
- Prometheus Monitoring
- Grafana Dashboard

GitHub Actions automates deployment by securely connecting to the VPS through SSH and updating the running application.

---

# License

This project was developed as part of a Capstone Project for academic purposes.