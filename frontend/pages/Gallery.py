import os
import time
from datetime import date
from typing import List, Dict, Any

import requests
import streamlit as st

# -----------------------------
# Configuration
# -----------------------------

import os

API_URL = os.getenv(
    "PIXELFORGE_API_URL",
    "http://backend:8000",
)

DISPLAY_API_URL = os.getenv(
    "DISPLAY_API_URL",
    "http://localhost:8000",
)

DEFAULT_BRAND = os.getenv(
    "PIXELFORGE_BRAND_ID",
    "PixelForge",
)

REQUEST_TIMEOUT = 10


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="PixelForge Gallery",
    page_icon="🎨",
    layout="wide",
)


# -----------------------------
# API Layer
# -----------------------------


@st.cache_data(ttl=60)
def fetch_gallery(
    brand_id,
    verdict,
    preset_name,
    start_date,
    end_date,
    limit,
    offset,
):

    params = {
        "brand_id": brand_id,
        "limit": limit,
        "offset": offset,
    }

    if verdict != "All":
        params["verdict"] = verdict

    if preset_name != "All":
        params["preset_name"] = preset_name

    if start_date:
        params["start_date"] = start_date.isoformat()

    if end_date:
        params["end_date"] = end_date.isoformat()

    response = requests.get(
        f"{API_URL}/gallery/",
        params=params,
        timeout=REQUEST_TIMEOUT,
    )

    response.raise_for_status()
    return response.json()


def build_image_url(path: str):

    if not path:
        return ""

    if path.startswith("http"):
        return path

    return f"{DISPLAY_API_URL}/" f"{path.lstrip('/')}"


# -----------------------------
# Header
# -----------------------------

st.title("🎨 PixelForge Gallery")

st.write("""
Browse generated and edited AI images.

Filter artwork by brand,
moderation status, preset, and date.
""")


# -----------------------------
# Sidebar Filters
# -----------------------------

st.sidebar.header("Gallery Filters")


selected_brand = st.sidebar.selectbox(
    "Brand",
    [
        DEFAULT_BRAND,
    ],
)


selected_verdict = st.sidebar.selectbox(
    "Verdict",
    [
        "All",
        "ALLOW",
        "BLOCK",
        "HUMAN_REVIEW",
    ],
)


selected_preset = st.sidebar.selectbox(
    "Preset",
    [
        "All",
        "Inpainting",
        "Photorealistic",
        "Anime",
        "Watercolor",
        "Sketch",
    ],
)


selected_dates = st.sidebar.date_input(
    "Date Range",
    value=[],
)


start_date = None
end_date = None


if len(selected_dates) == 2:

    start_date = selected_dates[0]
    end_date = selected_dates[1]

# -----------------------------
# Pagination
# -----------------------------

if "gallery_offset" not in st.session_state:
    st.session_state.gallery_offset = 0


page_size = st.sidebar.selectbox(
    "Images per page",
    [10, 20, 50],
    index=1,
)


# -----------------------------
# Refresh
# -----------------------------

if st.button("🔄 Refresh Gallery"):

    st.cache_data.clear()

    st.rerun()


# -----------------------------
# Load Gallery
# -----------------------------

with st.spinner("Loading gallery..."):

    images = fetch_gallery(
        brand_id=selected_brand,
        verdict=selected_verdict,
        preset_name=selected_preset,
        start_date=start_date,
        end_date=end_date,
        limit=page_size,
        offset=st.session_state.gallery_offset,
    )


# -----------------------------
# Display Gallery
# -----------------------------

if not images:

    st.info("No images found.")


else:

    st.success(f"{len(images)} artworks found")

    columns = st.columns(3)

    for index, item in enumerate(images):

        with columns[index % 3]:

            image_url = build_image_url(
                item.get(
                    "image_url",
                    "",
                )
            )

            if image_url:

                st.image(
                    image_url,
                    use_container_width=True,
                )

            else:

                st.warning("Missing image")

            st.caption(
                item.get(
                    "prompt",
                    "",
                )
            )

            with st.expander("Generation Details"):

                st.write(f"**Verdict:** " f"{item.get('verdict', 'Unknown')}")

                st.write(f"**Cost:** " f"${item.get('cost_usd', 0):.2f}")

                st.write(f"**Preset:** " f"{item.get('preset_name', 'N/A')}")

                st.write(f"**Model:** " f"{item.get('model_name', 'N/A')}")

                st.write(
                    f"**Image Settings:** "
                    f"{item.get('image_size', 'N/A')} | "
                    f"{item.get('image_quality', 'N/A')}"
                )

                if item.get("negative_prompt"):

                    st.write("**Negative Prompt:**")

                    st.write(item["negative_prompt"])

                st.write(f"**Created:** " f"{item.get('created_at', 'Unknown')}")
    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:

        if st.button("⬅ Previous"):

            if st.session_state.gallery_offset >= page_size:

                st.session_state.gallery_offset -= page_size

                st.cache_data.clear()

                st.rerun()

    with col2:

        st.write(
            f"Showing {st.session_state.gallery_offset + 1}"
            f" - "
            f"{st.session_state.gallery_offset + len(images)}"
        )

    with col3:

        if st.button("Next ➡"):

            if len(images) == page_size:

                st.session_state.gallery_offset += page_size

                st.cache_data.clear()

                st.rerun()


# -----------------------------
# Diagnostics
# -----------------------------

with st.sidebar:

    st.header("System Info")

    st.write("API:", DISPLAY_API_URL)

    st.write(
        "Brand:",
        selected_brand,
    )

    if "api_latency" in st.session_state:

        st.write(
            "Response time:",
            f"{st.session_state['api_latency']}s",
        )
