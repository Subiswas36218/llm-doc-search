import streamlit as st
import requests

# Backend URL
API_URL = "http://localhost:8000"

st.set_page_config(page_title="AI Document Assistant", layout="wide")

st.title("📄 AI Document Search Assistant")

# -----------------------------
# 📂 FILE UPLOAD SECTION
# -----------------------------
st.header("📂 Upload Document")

uploaded_file = st.file_uploader(
    "Upload PDF / TXT / DOCX",
    type=["pdf", "txt", "docx"]
)

if uploaded_file is not None:
    if st.button("Upload File"):
        with st.spinner("Uploading and processing..."):

            files = {
                "file": (uploaded_file.name, uploaded_file, uploaded_file.type)
            }

            try:
                response = requests.post(f"{API_URL}/upload/", files=files)

                if response.status_code == 200:
                    data = response.json()
                    st.success("✅ File processed successfully!")
                    st.write(f"Chunks added: {data['chunks_added']}")
                else:
                    st.error(response.json()["detail"])

            except Exception as e:
                st.error(f"Error: {e}")

# -----------------------------
# 🔍 QUERY SECTION
# -----------------------------
st.header("🔍 Ask Questions")

query = st.text_input("Enter your question:")

if st.button("Search"):
    if not query.strip():
        st.warning("⚠️ Please enter a question")
    else:
        with st.spinner("Generating answer..."):
            try:
                response = requests.post(
                    f"{API_URL}/query/",
                    params={"q": query}
                )

                if response.status_code == 200:
                    answer = response.json()["answer"]

                    st.subheader("💡 Answer")
                    st.write(answer)

                else:
                    st.error(response.json()["detail"])

            except Exception as e:
                st.error(f"Error: {e}")

# -----------------------------
# 📌 FOOTER
# -----------------------------
st.markdown("---")
st.caption("Built with FastAPI + FAISS + OpenAI 🚀")