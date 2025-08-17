from langchain.schema import HumanMessage
from src.gemini import llm

def analyze_medical_image(base64_image, patient_symptoms):

    message = HumanMessage(
            content=[
                {"type": "text", "text": f"""Analyze the following medical image and provide **only** the key observations:
                - Correlate findings with patient symptoms: {patient_symptoms}
                - Identify observed abnormalities
                - Suggest possible conditions
                - Indicate affected organs
                - Propose prevention strategies (if applicable)
                🚫 **DO NOT** include:
                - Formal document elements (e.g., "Physician Name", "Signature")
                - Assumptions beyond what can be inferred from the image
                - General disclaimers or irrelevant text
                Keep the response **detailed, structured, and strictly medical**.
                """},
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                }
            ]
        )
    
    # Invoke the LLM with the message
    image_insights = llm.invoke([message])
    return image_insights