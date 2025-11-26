import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class SymptomChecker:
    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables.")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')

    def analyze_symptoms(self, symptoms):
        """
        Analyzes symptoms using Gemini and returns a structured response with disease matches.
        """
        prompt = f"""
        Act as a professional medical symptom checker AI. 
        User is reporting the following symptoms: "{symptoms}"

        Please analyze these symptoms and provide a JSON response with the following structure:

        {{
            "risk_level": "Low/Moderate/High/Critical",
            "risk_explanation": "Brief explanation of why this risk level",
            "matched_diseases": [
                {{
                    "disease_name": "Name of the disease",
                    "all_symptoms": ["Complete list", "of all symptoms", "associated with this disease"],
                    "specialist": "Type of specialist doctor to consult (e.g., Cardiologist, Neurologist, General Practitioner)",
                    "urgency": "When to see doctor (e.g., Immediately, Within 24 hours, Within a week)"
                }}
            ],
            "general_recommendations": "General actionable advice",
            "disclaimer": "I am an AI, not a doctor. This is for informational purposes only and does not constitute medical advice."
        }}

        Important:
        - List 3-5 diseases that match the reported symptoms
        - For each disease, include ALL typical symptoms (not just the ones user reported)
        - Recommend the appropriate specialist for each disease
        - Keep tone empathetic but professional
        - Return ONLY valid JSON, no additional text
        """

        try:
            response = self.model.generate_content(prompt)
            # Try to parse JSON response
            import json
            import re
            
            # Extract JSON from response (in case there's extra text)
            text = response.text.strip()
            
            # Try to find JSON object in the response
            json_match = re.search(r'\{.*\}', text, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                return json.loads(json_str)
            else:
                # If no JSON found, return the raw text
                return {"error": "Could not parse response", "raw_response": text}
                
        except json.JSONDecodeError as e:
            return {"error": f"JSON parsing error: {str(e)}", "raw_response": response.text}
        except Exception as e:
            return {"error": f"Error analyzing symptoms: {str(e)}"}
