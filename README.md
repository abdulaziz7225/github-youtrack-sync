# GitHub to YouTrack Issue Sync

This project provides a tool to **import issues from a GitHub repository into YouTrack** and keep them synchronized. Any updates made to GitHub issues (such as title, description, status, or assignee) are automatically reflected in the corresponding YouTrack issues.

## Features

* Import all issues from a specified GitHub repository into a target YouTrack project.
* Map GitHub issue properties to YouTrack task fields (ID, title, description, status, etc.).
* Continuous synchronization between GitHub and YouTrack:

  * When an issue changes in GitHub, the update is mirrored in YouTrack.
  * New issues in GitHub are automatically created in YouTrack.
  * Status changes are kept in sync.

## Prerequisites

* A **GitHub Personal Access Token** with repository read access.
* A **YouTrack Permanent Token** with project write permissions.
* Python 3.9+ (or the runtime of your chosen language).

## Configuration

Create an environment file (`.env`) with the following fields:

```.env
GITHUB_ACCESS_TOKEN=ghp_GitHubAccessTokenHere
YOUTRACK_URL=https://example.youtrack.cloud
YOUTRACK_ACCESS_TOKEN=YouTrackAccessTokenHere
```

* GITHUB_ACCESS_TOKEN: Personal Access Token for GitHub.
* YOUTRACK_URL: Base URL of your YouTrack instance.
* YOUTRACK_ACCESS_TOKEN: Permanent token for YouTrack.

## Usage

1. Clone the repository:

   ```bash
   git clone git@github.com:abdulaziz7225/github-youtrack-sync.git
   cd github-youtrack-sync
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the program:

   ```bash
   python main.py
   ```

   The tool will import issues from the specified GitHub repository and create corresponding issues in YouTrack.

4. To enable synchronization, run the program as a service or schedule it to poll for changes (e.g., via `cron` or systemd).
