import os
from dotenv import load_dotenv
from github import Auth, Github, GithubIntegration


def get_all_repo_issues(token, repo_name):
    """
    Fetches all issues and their comments from a specific GitHub repository.

    Args:
        token (str): Your GitHub Personal Access Token.
        repo_name (str): The name of the repository (e.g., "owner/repo").
    """
    if not token:
        raise ValueError(
            "GitHub token not found. Make sure it's set in your .env file.")

    try:
        # Authenticate with the GitHub API
        auth = Auth.Token(token)
        g = Github(auth=auth)
        print(f"Successfully authenticated. Fetching data from '{repo_name}'...")

        # Get the repository object
        repo = g.get_repo(repo_name)

        # Get all issues from the repository (both open and closed)
        all_issues = repo.get_issues(state="open")
        print(f"Found {all_issues.totalCount} issues. Processing ...\n")

        for issue in all_issues:
            print("==================================================")
            print(f"Issue #{issue.number}: {issue.title}")
            print(f"  - ID (Number): {issue.number}")
            print(f"  - Author: {issue.user.login}")
            print(f"  - Created At: {issue.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"  - State: {issue.state}")

    except Exception as e:
        print(f"An error occurred during authentication of API call: {e}")

if __name__ == "__main__":
    # Load environment variables from the .env file
    load_dotenv()

    # Retrieve the access token
    github_token = os.getenv("GITHUB_ACCESS_TOKEN")

    # Retrieve the repository name
    repository_owner = "rustwasm"
    repository_name = "rustwasm.github.io"
    repository = f"{repository_owner}/{repository_name}"

    get_all_repo_issues(github_token, repository)
