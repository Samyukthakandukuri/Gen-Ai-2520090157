
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key)

# Get the user's prompt
prompt = input("Enter your prompt: ")

# Generate Gemini response
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

answer = response.text

print("\nGemini Response:")
print(answer)

# Save prompt and response in results/history.txt
results_dir = Path(__file__).parent / "results"
results_dir.mkdir(exist_ok=True)

history_file = results_dir / "history.txt"

with open(history_file, "a", encoding="utf-8") as file:
    file.write(f"Prompt: {prompt}\n")
    file.write(f"Response: {answer}\n")
    file.write("-" * 50 + "\n")

print(f"\nPrompt and response saved to: {history_file}")
