from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from src.gemini import llm

def generate_medical_report(patient_details, image_insights):

        report_prompt = PromptTemplate(
            template="""Based on the following details, generate a **detailed, structured medical report**:
            1. **Patient Details:** {patient_details}
            2. **Image Insights:** {image_insights}

            **Your report should include:
            - **Patient summary** (brief overview)
            - **Observed abnormalities** (with medical relevance)
            - **Possible conditions/diagnosis**
            - **Recommendations or next steps** (if applicable)

            🚫 **DO NOT** include:
            - Physician name, signature, or formal document headers
            - Extra disclaimers or non-medical text
            - Assumptions not supported by findings

            **Report:**
            """,
            input_variables=["patient_details", "image_insights"],
        )
        
        # Create the LLM chain for generating the report
        report_chain = LLMChain(llm=llm, prompt=report_prompt)
        full_report = report_chain.run(patient_details=patient_details, image_insights=str(image_insights))
        
        return full_report