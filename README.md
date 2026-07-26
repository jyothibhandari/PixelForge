# PixelForge 🎨

**PixelForge** is a moderated, provenance-aware AI creative studio that enables users to generate and edit AI images while promoting responsible AI practices.

The platform combines a **Streamlit frontend**, **FastAPI backend**, **SQLite database**, **Prometheus monitoring**, and **Grafana dashboards** into a complete AI image generation and management solution.

---

# Live Deployment

| Service | URL |
|---------|-----|
| 🎨 Frontend | https://pixelforge.starlightjoy.com/ |
| ⚙️ Backend API | https://api.starlightjoy.com/ |
| 📊 Grafana Dashboard | https://grafana.starlightjoy.com/ |
| 📈 Prometheus | https://prometheus.starlightjoy.com/ |

---

# Features

## 🎨 AI Image Generation

Generate high-quality AI images using natural language prompts.

Users can configure:

- Prompt
- Negative Prompt
- Style Preset
- Brand Identifier

The backend processes the request using the configured AI image generation model.

---

## 🛡 Prompt Moderation

Every prompt is automatically moderated before image generation.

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

Unsafe prompts are rejected before reaching the AI model.

---

## 🖌 AI Image Editing (Inpainting)

Users can edit existing images by:

- Uploading an image
- Uploading a mask
- Describing the desired changes

Example:

```
Replace the background with a tropical beach.
```

Editing workflow:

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

## 🏷 AI Watermarking

Every generated or edited image automatically includes the visible watermark:

```
PixelForge AI
```

This provides provenance by clearly identifying AI-generated content.

---

## 🎭 Style Presets

PixelForge includes reusable AI prompt presets such as:

- Cinematic
- Product Photography
- Anime

Each preset automatically applies:

- Prompt enhancement
- Negative prompts
- Image quality settings

---

## 💰 Budget Management

Each image generation has an estimated generation cost.

Example:

| Model | Size | Quality | Estimated Cost |
|--------|------|----------|----------------|
| GPT Image 1 | 1024×1024 | Standard | $0.04 |

Each brand has a configurable monthly budget.

When the budget limit is exceeded, the API returns:

```
HTTP 429 Too Many Requests
```

---

## 📊 Monitoring

Application metrics are collected using **Prometheus** and visualised in **Grafana**.

Tracked metrics include:

- Total image generations
- Prompt moderation events
- API request latency
- Budget consumption
- Generation cost

---

# System Architecture

```
                  Streamlit Frontend
                         │
                         ▼
                   FastAPI Backend
                         │
     ┌─────────────┬─────────────┬─────────────┐
     │             │             │
     ▼             ▼             ▼
 Moderation   Budget Control   Style Presets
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

### Backend

- FastAPI
- SQLAlchemy
- Pydantic

### Frontend

- Streamlit

### Database

- SQLite

### AI Services

- OpenAI Image Generation API
- OpenAI Moderation API

### Monitoring

- Prometheus
- Grafana

### DevOps

- Docker
- Docker Compose
- GitHub Actions (Continuous Integration)
- Hostinger VPS

---

# Project Structure

```
PixelForge/
│
├── backend/
├── frontend/
├── monitoring/
├── prometheus/
├── uploads/
├── tests/
├── .github/
│   └── workflows/
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

## Clone the repository

```bash
git clone https://github.com/jyothibhandari/PixelForge.git
cd PixelForge
```

---

## Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key

DATABASE_URL=sqlite:///./pixelforge.db

MONTHLY_BUDGET=25

DEFAULT_BRAND=PixelForge
```

---

# Running Locally

Build and start the application:

```bash
docker compose up --build
```

Run in detached mode:

```bash
docker compose up -d --build
```

---

# Local Services

| Service | URL |
|---------|-----|
| Frontend | http://localhost:8502 |
| Backend API | http://localhost:8001 |
| API Documentation | http://localhost:8001/docs |
| Prometheus | http://localhost:9091 |
| Grafana | http://localhost:3002 |

---

# Running Tests

Execute the automated test suite:

```bash
pytest
```

---

# Monitoring

Metrics endpoint:

```
http://localhost:8001/metrics
```

The monitoring system tracks:

- Image generation requests
- Prompt moderation events
- Budget usage
- API latency
- Image generation cost

---

# Continuous Integration

The project uses **GitHub Actions** to automatically validate every push and pull request.

The CI pipeline performs the following tasks:

- Checks out the source code
- Sets up Python 3.14
- Installs project dependencies
- Runs the automated Pytest suite
- Verifies the Docker build

Only changes that successfully pass all checks are considered ready for deployment.

---

# Production Deployment

PixelForge is deployed on a **Hostinger VPS** using Docker Compose.

The production environment includes:

- Streamlit Frontend
- FastAPI Backend
- SQLite Database
- Prometheus Monitoring
- Grafana Dashboards
- Nginx Reverse Proxy
- HTTPS with Let's Encrypt SSL

Each service is exposed through its own secure subdomain:

- https://pixelforge.starlightjoy.com/
- https://api.starlightjoy.com/
- https://grafana.starlightjoy.com/
- https://prometheus.starlightjoy.com/

---

# Author

**Jyothi Bhandari**
