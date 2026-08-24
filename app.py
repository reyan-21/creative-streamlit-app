import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from streamlit_drawable_canvas import st_canvas
import io

# Page Config
st.set_page_config(page_title="Creative Studio", page_icon="🎨", layout="wide")

st.sidebar.title("🎨 Creative Navigation")
app_mode = st.sidebar.radio("Select a Tool:", ["Meme Generator", "Symmetry Drawing"])

# ==========================================
# TOOL 1: MEME GENERATOR
# ==========================================
if app_mode == "Meme Generator":
    st.title("😂 Meme Generator Pro")
    st.write("Apni image upload karo aur custom meme banao!")

    col1, col2 = st.columns([1, 1])

    with col1:
        uploaded_file = st.file_uploader("Upload an Image (JPG/PNG)", type=["jpg", "png", "jpeg"])
        top_text = st.text_input("Top Text", "WHEN YOU REALIZE")
        bottom_text = st.text_input("Bottom Text", "TOMORROW IS MONDAY")
        
        text_color = st.color_picker("Text Color", "#FFFFFF")
        font_size = st.slider("Font Size", 20, 150, 60)

    with col2:
        if uploaded_file is not None:
            # Open Image
            image = Image.open(uploaded_file).convert("RGBA")
            
            # Prepare to draw
            draw = ImageDraw.Draw(image)
            
            # Try to load a default font, otherwise use default PIL font
            try:
                # Windows default font, change path for Mac/Linux if needed (e.g., "/Library/Fonts/Impact.ttf")
                font = ImageFont.truetype("impact.ttf", font_size)
            except IOError:
                font = ImageFont.load_default()

            # Helper function for drawing text with a black outline (classic meme style)
            def draw_text(text, position):
                # We calculate text bounding box to center it
                bbox = draw.textbbox((0, 0), text, font=font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]
                
                x = (image.width - text_width) / 2
                if position == "top":
                    y = 10
                else:
                    y = image.height - text_height - 20

                # Draw Outline
                outline_color = "black"
                thickness = 3
                for adj_x in range(-thickness, thickness+1):
                    for adj_y in range(-thickness, thickness+1):
                        draw.text((x+adj_x, y+adj_y), text, font=font, fill=outline_color)
                # Draw Main Text
                draw.text((x, y), text, fill=text_color, font=font)

            draw_text(top_text.upper(), "top")
            draw_text(bottom_text.upper(), "bottom")

            # Show Image
            st.image(image, caption="Your Meme", use_container_width=True)

            # Download Button
            buf = io.BytesIO()
            image.convert("RGB").save(buf, format="JPEG")
            byte_im = buf.getvalue()
            
            st.download_button(
                label="📥 Download Meme",
                data=byte_im,
                file_name="my_meme.jpg",
                mime="image/jpeg",
                use_container_width=True
            )
        else:
            st.info("👈 Please upload an image to start generating memes.")

# ==========================================
# TOOL 2: SYMMETRY DRAWING
# ==========================================
elif app_mode == "Symmetry Drawing":
    st.title("🦋 Symmetry Drawing (Simplified)")
    st.write("Left side par draw karo, aur 'Generate Symmetry' dabao to right side mirror ho jayega!")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Draw Here (Left Half)")
        stroke_width = st.slider("Stroke Width: ", 1, 25, 5)
        stroke_color = st.color_picker("Stroke Color: ", "#FFFFFF")
        bg_color = st.color_picker("Background Color: ", "#000000")

        # Create a canvas component
        canvas_result = st_canvas(
            fill_color="rgba(255, 165, 0, 0.3)",  # Fixed fill color with some opacity
            stroke_width=stroke_width,
            stroke_color=stroke_color,
            background_color=bg_color,
            height=400,
            width=400,
            drawing_mode="freedraw",
            key="canvas",
        )

    with col2:
        st.subheader("Symmetrical Result")
        if canvas_result.image_data is not None:
            # Convert canvas data (numpy array) to PIL Image
            img = Image.fromarray(canvas_result.image_data.astype('uint8'), 'RGBA')
            
            # Process Symmetry (Mirror Left to Right)
            width, height = img.size
            left_half = img.crop((0, 0, width // 2, height))
            right_half = left_half.transpose(Image.FLIP_LEFT_RIGHT)
            
            # Create final symmetrical image
            sym_img = Image.new('RGBA', (width, height), bg_color)
            sym_img.paste(left_half, (0, 0), left_half)
            sym_img.paste(right_half, (width // 2, 0), right_half)

            st.image(sym_img, caption="Symmetrical Masterpiece")

            # Download Button
            buf_sym = io.BytesIO()
            sym_img.convert("RGB").save(buf_sym, format="PNG")
            byte_sym = buf_sym.getvalue()
            
            st.download_button(
                label="📥 Download Artwork",
                data=byte_sym,
                file_name="symmetry_art.png",
                mime="image/png",
                use_container_width=True
            )