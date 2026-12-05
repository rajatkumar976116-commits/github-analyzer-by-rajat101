import os
import requests
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

def get_pr_details(pr_url):
    try:
        parts = pr_url.strip("/").split("/")
        owner = parts[-4]
        repo = parts[-3]
        pr_number = parts[-1]
    except Exception:
        return None, "Invalid GitHub PR URL format. Example: https://github.com/owner/repo/pull/1"

    headers = {"Accept": "application/vnd.github.v3+json"}
    
    # Check if Token exists and attach correctly
    if GITHUB_TOKEN and len(GITHUB_TOKEN.strip()) > 0:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN.strip()}"

    api_url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}/files"
    
    try:
        response = requests.get(api_url, headers=headers)

        if response.status_code == 404:
            return None, "PR not found or Repository is Private. Please check your GitHub Token in .env file."
        elif response.status_code == 403:
            return None, "GitHub API Rate limit exceeded. Add a GITHUB_TOKEN in your .env file."
        elif response.status_code != 200:
            return None, f"GitHub API Error ({response.status_code}): {response.json().get('message', 'Failed to fetch PR')}"

        files_data = response.json()
        if not files_data:
            return None, "No changed files found in this Pull Request."

        changed_files = []
        for file in files_data:
            changed_files.append({
                "filename": file.get("filename"),
                "patch": file.get("patch", "No patch available (binary or large file)")
            })

        return changed_files, None

    except Exception as e:
        return None, f"Network Error: {str(e)}"