import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_code(files):
    if not files:
        return "No files to analyze."

    prompt = "You are an expert code reviewer and bug finder. Review the following code changes from a Pull Request. Identify potential bugs, security issues, performance problems, and summarize the key changes:\n\n"
    
    for file in files:
        filename = file.get('filename', 'Unknown File')
        status = file.get('status', 'modified')  # Safely get status if present, else default
        patch = file.get('patch', 'No patch available')
        
        prompt += f"--- File: {filename} (Status: {status}) ---\n{patch}\n\n"

    try:
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=[
                {"role": "system", "content": "You are a helpful GitHub Code Review Assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"OpenAI API Error: {str(e)}"