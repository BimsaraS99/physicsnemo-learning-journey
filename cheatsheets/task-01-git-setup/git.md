# Git cheat sheet

## Every day

| Command | What it does |
|---|---|
| `git status` | Shows changed and staged files |
| `git diff` | Shows changes that are not staged yet |
| `git add .` | Stages all changes in this folder |
| `git commit -m "Message"` | Saves the staged changes as a snapshot |
| `git push` | Sends commits to GitHub |
| `git pull` | Gets new commits from GitHub |
| `git log --oneline` | Shows the history, one line per commit |

## Undo

| Command | What it does |
|---|---|
| `git restore FILE` | Throws away unstaged changes in a file. They cannot be recovered |
| `git restore --staged FILE` | Unstages a file and keeps the changes |

## Start a new repo

| Command | What it does |
|---|---|
| `git init -b main` | Starts Git in this folder |
| `git config user.email "ADDRESS"` | Sets the commit email for this repo |
| `git remote add origin URL` | Connects the folder to GitHub |
| `git push -u origin main` | First push. Afterwards use `git push` |
