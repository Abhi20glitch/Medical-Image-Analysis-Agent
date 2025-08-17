import base64
import streamlit as st
import requests
from PIL import Image

API_BASE_URL = "http://127.0.0.1:8000"

def process_uploaded_image(uploaded_file):
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption='Uploaded Image')
        file_content = uploaded_file.getvalue()
        base64_image = base64.b64encode(file_content).decode('utf-8')
        return base64_image
    return None

def main():
    st.title("🏥 AI-Powered Medical Image Analysis Agent")
    st.write("Upload a medical image and provide patient details for analysis and report generation.")

    user_id = st.text_input("Enter User ID", placeholder="e.g., user001")
    if not user_id:
        st.warning("Please enter a User ID to proceed.")
        return

    # Retrieve Conversation History
    if st.button("Load Previous Conversations"):
        try:
            resp = requests.get(f"{API_BASE_URL}/conversations/{user_id}", timeout=60)
            if resp.ok:
                history = resp.json()
                if history:
                    st.subheader("Conversation History")
                    for item in history:
                        st.markdown(f"**Timestamp:** {item['timestamp']}")
                        st.markdown(item["content"])
                        st.markdown("---")
                    download_data = "\n\n---\n\n".join(
                        [f"Timestamp: {i['timestamp']}\n\n{i['content']}" for i in history]
                    )
                    st.download_button(
                        label="Download Conversation History",
                        data=download_data,
                        file_name=f"{user_id}_medical_history.txt",
                        mime="text/plain",
                    )
                else:
                    st.info("No previous conversations found.")
            else:
                st.error(f"Failed to retrieve conversation history: {resp.text}")
        except requests.RequestException as e:
            st.error(f"Error connecting to backend: {e}")

    uploaded_image = st.file_uploader("Upload Medical Image", type=["png", "jpg", "jpeg"])
    base64_image = process_uploaded_image(uploaded_image)

    with st.form("patient_form"):
        patient_name = st.text_input("Patient Name", "John Doe")
        patient_age = st.number_input("Age", min_value=0, max_value=120, value=45)
        patient_gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        patient_symptoms = st.text_input("Symptoms", "Shortness of breath, cough")
        submit_button = st.form_submit_button("Generate Medical Report")

    if submit_button:
        if not base64_image:
            st.error("Please upload an image first.")
        else:
            payload = {
                "patient_details": {
                    "name": patient_name,
                    "age": int(patient_age),
                    "gender": patient_gender,
                    "symptoms": patient_symptoms,
                },
                "base64_image": base64_image,
                "user_id": user_id,
            }
            try:
                with st.spinner("Analyzing image and generating report..."):
                    resp = requests.post(f"{API_BASE_URL}/analyze-image", json=payload, timeout=180)
                if resp.ok:
                    data = resp.json()
                    st.subheader("Generated Medical Report")
                    st.markdown(data["full_report"])
                else:
                    st.error(f"Error generating report: {resp.text}")
            except requests.RequestException as e:
                st.error(f"Error connecting to backend: {e}")

    st.markdown("## Agent Assistant")
    st.write("Ask the agent a question about your medical history or for medical information.")
    agent_user_query = st.text_input("Enter your query for the agent")
    if st.button("Ask Agent") and agent_user_query:
        try:
            with st.spinner("Processing your query..."):
                resp = requests.post(
                    f"{API_BASE_URL}/agent-query",
                    json={"query": agent_user_query, "user_id": user_id},
                    timeout=120,
                )
            if resp.ok:
                st.markdown("### Agent Response")
                st.markdown(resp.json()["response"])
            else:
                st.error(f"Error processing query: {resp.text}")
        except requests.RequestException as e:
            st.error(f"Error connecting to backend: {e}")

if __name__ == "__main__":
    main()