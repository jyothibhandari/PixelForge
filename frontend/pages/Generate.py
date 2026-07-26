import streamlit as st

from utils import DISPLAY_API_URL, get_presets, generate_image

st.title("🎨 Generate Image")

presets = get_presets()

preset_names = [p["name"] for p in presets]

selected = st.selectbox("Choose Style", preset_names)

prompt = st.text_area("Prompt", placeholder="A futuristic city at sunset")

negative = st.text_area("Negative Prompt", placeholder="blurry, low quality")

brand = st.text_input("Brand", "PixelForge")

if st.button("Generate"):
    request = {
        "prompt": prompt,
        "negative_prompt": negative,
        "preset": selected,
        "brand_id": brand,
    }

    data = {}

    with st.spinner("Generating your AI image... Please don't close this page."):
        result = generate_image(request)
    # data = result.json()
    # st.write(result.status_code)
    # st.write(result.text)

    if result.status_code == 200:
        data = result.json()

        if data.get("success"):
            image_url = f"{DISPLAY_API_URL}{data['image_path']}"
            # st.write(image_url)  # Temporary, for debugging
            st.success("Image generated successfully")
            st.image(
                f"{DISPLAY_API_URL}{data['image_path']}",
                width=350,  # small preview
            )
        else:
            st.error(data.get("message", "Generation failed"))
    else:
        try:
            error = result.json()
            st.error(error.get("detail", "Image generation failed"))
        except Exception:
            st.error("Server error")

    if data.get("moderation"):
        st.warning(data["moderation"])
