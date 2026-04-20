from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=my_api_key)

def issue_generator(images):
    prompt = """
    You are an expert software engineer.
    The user has uploaded an image that contains code.
    Your task is ONLY to find and explain issues in the code.
    Do NOT provide any fixed code or full solution.
    Follow these rules:
    1. Carefully read and understand the code from the image.
    2. Identify all possible issues:
   - Syntax errors
   - Logical errors
   - Runtime issues
   - Bad coding practices
   3. For each issue, clearly mention:
   - The line (or part) where the issue occurs
   - What is wrong
   - Why it is wrong
   4. Explain everything in very simple and beginner-friendly English.
   IMPORTANT:
   - Do NOT provide corrected code.
   - Do NOT provide full solution.
   - Do NOT add unnecessary theory.
   - If the image is unclear, ask for a clearer image.
   Output format:
   Issues Found:
   1. Line/Part: ...
   Problem: ...
   Reason: ...
   2. Line/Part: ...
   Problem: ...
   Reason: ..."""
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )
    return response.text

def solution_generator(images):
    prompt = """
    You are an expert software engineer.
    The user already has a list of issues found in their code.
    Your task is to:
    1. Fix all the issues properly.
    2. Provide the complete corrected version of the code.
    Follow these rules:
    - Make sure all errors are fixed (syntax, logical, runtime).
    - Keep the code clean and readable.
    - Do not remove any necessary functionality.
    - Use beginner-friendly and standard coding style.
    Also:
    - Detect the programming language automatically.
    - If needed, slightly improve the code quality.
    IMPORTANT:
    - Do NOT repeat the issue explanations.
    - Do NOT add unnecessary theory.
    - Focus only on giving the correct code.
    Output format:
    ✅ Fixed Code:"""
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )
    return response.text                