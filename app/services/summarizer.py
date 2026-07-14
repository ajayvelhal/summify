import os
import google.generativeai as genai

# genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
genai.configure(api_key="AQ.Ab8RN6IdYkWUGNryKK4RzNZR6w_mpXQDOTL6oWfuThaEkKPp0w")  # Replace with your actual API key

def generate_summary(text:str)->str:
  if not  text:
    return "No text provided for summarization."

  try:


    model = genai.GenerativeModel("gemini-2.0-flash")

    prompt = f"Provide a concise summary of this content:\n\n{text}"

    reponse = model.generate_content(prompt)

    return reponse.text
  except Exception as e:
    print(f"Error generating summary: {e}")
    return "An error occurred while generating the summary."
