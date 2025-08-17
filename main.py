from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

from src.utils import process_image_file
from src.image_analysis import analyze_medical_image
from src.medical_report import generate_medical_report
from src.memory import memory, save_conversation, retrieve_conversation
from src.react_agent import agent_query

app = FastAPI(title="Medical Image Analysis API",
              description="API for analyzing medical images and generating reports",
              version="1.0.0"
            )

# Pydantic models for request/response
class PatientDetails(BaseModel):
    name: str
    age: int
    gender: str
    symptoms: str

class ImageAnalysisRequest(BaseModel):
    patient_details: PatientDetails
    base64_image: str
    user_id: str

class AgentQueryRequest(BaseModel):
    query: str
    user_id: str

class ConversationHistory(BaseModel):
    content: str
    timestamp: str
    metadata: dict

class MedicalReportResponse(BaseModel):
    full_report: str

@app.post("/analyze-image", response_model=MedicalReportResponse)
async def analyze_image(request: ImageAnalysisRequest):
    try:
        pd = request.patient_details
        patient_details_str = f"Name: {pd.name}, Age: {pd.age}, Gender: {pd.gender}, Symptoms: {pd.symptoms}"

        image_insights = analyze_medical_image(request.base64_image, pd.symptoms)
        full_report = generate_medical_report(patient_details_str, image_insights)

        conversation_entry = f"""
            ### Patient Information
            {patient_details_str}

            ### Image Analysis
            {str(image_insights)}

            ### Medical Report
            {full_report}
            """

        save_conversation(memory, request.user_id, conversation_entry)

        return MedicalReportResponse(
            full_report=full_report
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/conversations/{user_id}", response_model=List[ConversationHistory])
async def get_conversations(user_id: str):
    try:
        return retrieve_conversation(memory, user_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/agent-query")
async def agent_query_endpoint(request: AgentQueryRequest):
    try:
        response = agent_query(request.query, request.user_id)
        interaction_entry = f"**Agent Query:** {request.query}\n\n**Agent Response:** {response}"
        save_conversation(memory, request.user_id, interaction_entry)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)