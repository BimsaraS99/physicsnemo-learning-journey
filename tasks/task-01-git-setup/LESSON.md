# Task 01: Git basics and your first note

**Goal:** understand what Git does, then publish this repo with a README, a `.gitignore` and your
first note.

## Part 1: Theory

### Git and GitHub are different things

- **Git** is a program on your computer. It records the history of a folder.
- **GitHub** is a website that stores a copy of that history online.

You can use Git without GitHub. GitHub adds a backup, sharing and a portfolio.

### The four places your work can be

```text
Working folder  --git add-->  Staging area  --git commit-->  Local history  --git push-->  GitHub
 (your files)                 (chosen for                    (saved on                     (online
                               next commit)                   your PC)                      copy)
```

Think of sending a parcel:

1. **Working folder:** things lying on your desk.
2. **Staging area:** things you put in the box.
3. **Commit:** you seal the box and write a label on it.
4. **Push:** you send the box to GitHub.

Saving a file in VS Code does not commit it. Committing does not put it on GitHub. Each step is separate.

### Words to know

| Word | Meaning |
|---|---|
| Repository (repo) | A folder whose history Git records |
| Commit | A saved snapshot, with a message |
| Branch | A line of commits. The main one here is called `main` |
| Remote | An online copy of the repo |
| `origin` | The usual nickname for your remote |
| `.gitignore` | A list of files Git should not track |

### Why `.gitignore` matters in AI projects

AI projects create large files: datasets, trained models and Python environments. GitHub blocks
normal files over 100 MB. You also must never push passwords or API keys. This repo is public, so
anyone can read them, and deleting the file later does not remove it from the history.

`.gitignore` only affects files Git is not tracking yet. Create it **before** your first commit.

### Good commit messages

Say what the commit does, in a few words.

- Good: `Add Git notes for Task 01`
- Poor: `update`, `changes`, `asdf`

## Part 2: Project

Run every command in PowerShell, inside `C:\Omniverse\PhysicsNeMo`.

### Step 1: Start Git in the folder

```powershell
git init -b main
```

### Step 2: Protect your email address

Every commit contains an email address, and in a public repo anyone can see it. GitHub gives you a
private address to use instead.

1. Open https://github.com/settings/emails
2. Turn on **Keep my email addresses private**.
3. Copy the address shown there that ends in `@users.noreply.github.com`.
4. Put it in this command, then run it:

```powershell
git config user.email "PASTE-YOUR-NOREPLY-ADDRESS-HERE"
```

Check it:

```powershell
git config user.email
```

### Step 3: Create `.gitignore`

In VS Code, create a file named exactly `.gitignore` in the main folder:

```text
# Python
__pycache__/
*.pyc
.venv/
.ipynb_checkpoints/

# Secrets
.env

# Large or generated files
data/
outputs/
checkpoints/
*.pt
*.pth
*.mdlus

# Editor
.vscode/
```

### Step 4: Create `README.md`

This is the front page of your portfolio. Create `README.md` in the main folder and write it
**in your own words**. Include:

- a title
- two or three sentences on what PhysicsNeMo is
- why you are learning it, and how it connects to equipment maintenance
- a link to the plan, written like this: `[Course plan](COURSE_PLAN.md)`
- a progress table, such as:

```markdown
| Task | Topic | Status |
|---|---|---|
| 01 | Git basics | In progress |
```

### Step 5: Look, then make your first commit

See what Git has noticed:

```powershell
git status
```

Stage everything:

```powershell
git add .
```

Look again. The files should now be listed under "Changes to be committed":

```powershell
git status
```

Commit:

```powershell
git commit -m "Add course plan, README and gitignore"
```

You may see a warning about `LF` and `CRLF`. It is about Windows line endings and is harmless here.

### Step 6: Connect to GitHub and push

```powershell
git remote add origin https://github.com/BimsaraS99/physicsnemo-learning-journey.git
```

```powershell
git push -u origin main
```

A browser window may ask you to sign in to GitHub. After this first push, `git push` alone is enough.
Open your repo page and check that the files are there.

### Step 7: Write your first note

Create `tasks/task-01-git-setup/notes.md`. Do not copy from this lesson. Close it and explain in your
own words:

1. What is the difference between Git and GitHub?
2. What are the four places your work can be, and which command moves it between them?
3. What does `.gitignore` do, and why does it matter in an AI project?
4. Which part confused you, and how did you solve it?

### Step 8: See a change, then undo one

1. In `README.md`, change the Task 01 status to `Done` and save.
2. See exactly what changed:

```powershell
git diff
```

3. Commit the README and your note:

```powershell
git add .
```

```powershell
git commit -m "Add Task 01 notes"
```

4. Now type some nonsense into `README.md` and save it.
5. Throw that change away. This permanently removes changes you have not staged in that file:

```powershell
git restore README.md
```

6. Open `README.md` and check that the nonsense is gone.

### Step 9: Make a cheat sheet and push

Create `cheatsheets/task-01-git-setup/git.md`. List each Git command you used, with one line on what it does. Then
stage, commit and push **without looking at the steps above**. That is the real test.

See your history:

```powershell
git log --oneline
```

## Part 3: Done when

- [ ] `README.md`, `.gitignore` and `COURSE_PLAN.md` are on GitHub
- [ ] `notes.md` is written in your own words
- [ ] `cheatsheets/task-01-git-setup/git.md` exists
- [ ] There are at least three commits with clear messages
- [ ] Your commits use the `noreply` email address

## Part 4: Review questions

Answer these when you say the task is finished:

1. You saved a file and ran `git commit`, but the change is not in the commit. What did you forget?
2. You committed, but the change is not on GitHub. What did you forget?
3. You pushed a password by accident, then deleted it in a new commit. Is it safe now? Why?

## If something goes wrong

| Message | Meaning | Fix |
|---|---|---|
| `not a git repository` | You are in the wrong folder | `cd C:\Omniverse\PhysicsNeMo` |
| `remote origin already exists` | You added the remote twice | Skip that command and push |
| `nothing to commit` | No saved changes | Save the file, then `git status` |
| `push declined due to email privacy restrictions` | A commit has your real email | Ask for help before changing anything |
