import os
import google.generativeai as genai

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

def generate_summary(text:str)->str:
  if not  text:
    return "No text provided for summarization."

  try:
    model = genai.GenerativeModel("gemini-3.5-flash")

    prompt = f"Provide a concise summary of this content:\n\n{text}"

    reponse = model.generate_content(prompt)

    return reponse.text
  except Exception as e:
    print(f"Error generating summary: {e}")
    return "An error occurred while generating the summary."
