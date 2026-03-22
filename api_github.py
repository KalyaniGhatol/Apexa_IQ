from fastapi import FastAPI
import requests

app = FastAPI()
GITHUB_API = "https://api.github.com"

def extract_repo_info(repo_url):

    parts = repo_url.strip("/").split("/")

    owner = parts[-2]
    repo = parts[-1]

    return owner, repo

def get_repo_stats(owner, repo):

    url = f"{GITHUB_API}/repos/{owner}/{repo}"

    response = requests.get(url)

    if response.status_code != 200:
        return {"error": "Repository not found"}

    data = response.json()

    stats = {
        "repository_name": data["name"],
        "owner": data["owner"]["login"],
        "stars": data["stargazers_count"],
        "forks": data["forks_count"],
        "watchers": data["watchers_count"],
        "open_issues": data["open_issues_count"],
        "language": data["language"]
    }

    return stats

def get_contributors(owner, repo):

    url = f"{GITHUB_API}/repos/{owner}/{repo}/contributors"

    response = requests.get(url)

    contributors = []

    if response.status_code == 200:

        for user in response.json():

            contributors.append({
                "username": user["login"],
                "contributions": user["contributions"]
            })

    return contributors

@app.get("/analyze")
def analyze_repository(repo_url: str):

    owner, repo = extract_repo_info(repo_url)

    stats = get_repo_stats(owner, repo)

    contributors = get_contributors(owner, repo)

    return {
        "repository_stats": stats,
        "contributors": contributors
    }