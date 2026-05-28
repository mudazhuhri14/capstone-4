import streamlit as st
from PIL import Image
from detections import detect_calories
 
st.set_page_config(
    page_title="Calory Detection App",
    page_icon="🍽️",
    layout="wide"
)
 
st.title("🍽️ Indonesian Food Calory Detection")
st.markdown("Upload gambar makanan untuk mendeteksi jenis makanan dan menghitung total kalori.")
 
# ── Upload gambar ──────────────────────────────────────────────────────────────
uploaded_file = st.file_uploader("Upload gambar makanan", type=["jpg", "jpeg", "png"])
 
if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
 
    col1, col2 = st.columns(2)
 
    with col1:
        st.subheader("📷 Gambar Input")
        st.image(image, use_container_width=True)
 
    # ── Deteksi ────────────────────────────────────────────────────────────────
    with st.spinner("Mendeteksi makanan..."):
        annotated_img, df_result, total_calories, status_html = detect_calories(image)
 
    with col2:
        st.subheader("🔍 Hasil Deteksi")
        st.image(annotated_img, use_container_width=True)
 
    # ── Status & Total Kalori ──────────────────────────────────────────────────
    st.markdown(status_html, unsafe_allow_html=True)
 
    st.metric(
        label="🔥 Total Kalori",
        value=f"{total_calories} kal"
    )
 
    # ── Tabel ringkasan ────────────────────────────────────────────────────────
    if not df_result.empty:
        st.subheader("📊 Ringkasan Deteksi")
        st.dataframe(
            df_result,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("Tidak ada makanan yang terdeteksi pada gambar ini.")