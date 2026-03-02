import requests
import sys
from datetime import datetime, timedelta

def check_github_smell(repo_url):
    # Extract owner/repo from URL
    parts = repo_url.rstrip('/').split('/')
    if len(parts) < 2:
        return {"error": "Invalid GitHub URL"}
    
    repo_id = f"{parts[-2]}/{parts[-1]}"
    api_url = f"https://api.github.com/repos/{repo_id}"
    
    try:
        response = requests.get(api_url, timeout=10)
        if response.status_code != 200:
            return {"error": f"Repo not found or API limit hit (Status: {response.status_code})"}
        
        data = response.json()
        
        # 1. Age Check (Created Date)
        created_at = datetime.strptime(data['created_at'], "%Y-%m-%dT%H:%M:%SZ")
        is_new = (datetime.now() - created_at).days < 30
        
        # 2. Activity Check (Last Push)
        pushed_at = datetime.strptime(data['pushed_at'], "%Y-%m-%dT%H:%M:%SZ")
        is_stale = (datetime.now() - pushed_at).days > 365
        
        # 3. Popularity Check (Stars & Forks)
        stars = data.get('stargazers_count', 0)
        forks = data.get('forks_count', 0)
        
        # 4. Maintenance (Open Issues vs Closed - Simplified)
        has_wiki = data.get('has_wiki', False)
        has_pages = data.get('has_pages', False)

        # Scoring Logic
        red_flags = []
        if is_new: red_flags.append("Repository is less than 30 days old (High Risk).")
        if is_stale: red_flags.append("No commits in the last year (Unmaintained).")
        if stars < 10: red_flags.append("Very low star count (< 10). Possible typo-squat or ghost project.")
        if not (has_wiki or has_pages): red_flags.append("No documentation/wiki/website linked.")

        return {
            "repo": repo_id,
            "status": "FAIL" if len(red_flags) > 1 else "PASS",
            "score": f"{stars} Stars / {forks} Forks",
            "red_flags": red_flags,
            "is_production_ready": not is_new and not is_stale and stars > 50
        }

    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(check_github_smell(sys.argv[1]))