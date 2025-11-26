import os
import sys

try:
    import streamlit
    import google.generativeai
    import dotenv
    print("Imports successful.")
except ImportError as e:
    print(f"Import failed: {e}")
    sys.exit(1)

from symptom_checker import SymptomChecker

# Mock API key for instantiation check
os.environ["GOOGLE_API_KEY"] = "AIzaSyBiqaQkT5hsrV0TWkc2fcDwVXkNXJtdVAA"
try:
    checker = SymptomChecker()
    print("SymptomChecker class instantiated successfully.")
except Exception as e:
    print(f"SymptomChecker instantiation failed: {e}")
    sys.exit(1)

print("Verification passed.")
