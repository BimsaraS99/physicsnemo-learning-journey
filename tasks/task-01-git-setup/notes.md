# Task 01 notes: Git basics

## Git and GitHub

- Git runs on the computer and records the history of a folder.
- GitHub is a website that keeps an online copy of that history.

## How work moves

| From | To | Command |
|---|---|---|
| Working folder | Staging area | `git add` |
| Staging area | Local history | `git commit` |
| Local history | GitHub | `git push` |

Saving a file does not commit it. Committing does not put it on GitHub.

## `.gitignore`

It lists files Git should not track. In AI projects this keeps out datasets, trained models, Python
environments and secrets. It has no effect on files that are already tracked, so create it before
the first commit.

## Public repo safety

- Every commit shows an email address. Use the GitHub `noreply` address.
- Deleting a password in a new commit does not make it safe, because it stays in the history.
  Change the password straight away.
