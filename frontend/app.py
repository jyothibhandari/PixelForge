import os
import time
from typing import List, Dict, Any

import requests
import streamlit as st

# -----------------------------
# Configuration
# -----------------------------

API_URL = os.getenv(
    "PIXELFORGE_API_URL",
    "http://backend:8000",
)

DISPLAY_API_URL = os.getenv(
    "DISPLAY_API_URL",
    "http://localhost:8000",
)

BRAND_ID = os.getenv(
    "PIXELFORGE_BRAND_ID",
    "PixelForge",
)

REQUEST_TIMEOUT = 10

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="PixelForge",
    page_icon="🎨",
    layout="wide",
)

# -----------------------------
# API Layer
# -----------------------------


@st.cache_data(ttl=60)
def fetch_gallery() -> List[Dict[str, Any]]:
    """
    Fetch gallery images from PixelForge API.
    Cached for 60 seconds.
    """

    try:
        start = time.time()

        response = requests.get(
            f"{API_URL}/gallery/",
            params={"brand_id": BRAND_ID},
            timeout=REQUEST_TIMEOUT,
        )

        response.raise_for_status()

        duration = time.time() - start
        st.session_state["api_latency"] = round(duration, 3)

        return response.json()

    except requests.exceptions.Timeout:
        st.error("The gallery service timed out. Please try again.")

    except requests.exceptions.ConnectionError as e:
        st.exception(e)

    except requests.exceptions.HTTPError as e:
        st.exception(e)

    except ValueError:
        st.error("Invalid response received from API.")

    return []


def build_image_url(path: str) -> str:
    """
    Convert relative paths to absolute URLs.
    """

    if not path:
        return ""

    if path.startswith("http"):
        return path

    return f"{DISPLAY_API_URL}/{path.lstrip('/')}"


# -----------------------------
# Header
# -----------------------------

st.title("🎨 PixelForge")

st.write("""
AI-powered creative studio.

Generate, edit, and manage AI images
with safety controls and cost tracking.
""")

st.caption("AI-generated artwork collection")

# -----------------------------
# Controls
# -----------------------------

if st.button("🔄 Refresh Gallery"):
    st.cache_data.clear()
    st.rerun()

# -----------------------------
# Load Gallery
# -----------------------------

with st.spinner("Loading gallery..."):
    images = fetch_gallery()

# -----------------------------
# Display Gallery
# -----------------------------

if not images:

    st.info("No images available yet.")

else:

    st.success(f"{len(images)} artworks found")

    cols = st.columns(3)

    for i, item in enumerate(images):

        with cols[i % 3]:

            image_url = build_image_url(item.get("image_url", ""))

            if image_url:
                try:
                    st.image(image_url, use_container_width=True)
                except Exception:
                    st.warning("Unable to display image.")
            else:
                st.warning("Missing image")

            st.caption(item.get("prompt", ""))

            with st.expander("Generation Details"):

                st.write(f"**Verdict:** {item.get('verdict', 'Unknown')}")

                st.write(f"**Cost:** ${item.get('cost_usd', 0):.2f}")

                st.write(f"**Preset:** {item.get('preset_name', 'N/A')}")

                st.write(f"**Model:** {item.get('model_name', 'N/A')}")

                st.write(f"**Size:** {item.get('image_size', 'N/A')}")

                st.write(f"**Quality:** {item.get('image_quality', 'N/A')}")

                if item.get("negative_prompt"):
                    st.write("**Negative Prompt:**")
                    st.write(item["negative_prompt"])

                st.write(f"**Created:** {item.get('created_at', 'Unknown')}")

    st.divider()

# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.success("Choose a feature from the menu")

    st.header("System Info")

    st.write("API:", DISPLAY_API_URL)
    st.write("Brand:", BRAND_ID)

    if "api_latency" in st.session_state:
        st.write(
            "Response time:",
            f"{st.session_state['api_latency']}s",
        )
