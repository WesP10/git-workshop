# Git cheat sheet

Back to the [workshop](README.md).

## The daily loop

```bash
git checkout main            # start from main
git pull                     # get the team's latest work
git checkout -b dev-yourname # make a branch (first time only)
# ...edit files...
git status                   # what changed?
git add <file>               # stage it
git commit -m "What and why" # save a snapshot
git push                     # send it to GitHub
```

Then open a pull request on GitHub and ask for a review.

## Commands

| Command | What it does |
|---|---|
| `git status` | Show what has changed |
| `git clone <url>` | Download a repo |
| `git add <file>` | Stage one file |
| `git add .` | Stage every change in this folder |
| `git commit -m "..."` | Save a snapshot with a message |
| `git push` | Send your commits to GitHub |
| `git push -u origin <branch>` | First push of a new branch |
| `git pull` | Get the latest from GitHub |
| `git checkout -b <name>` | Make a new branch and switch to it |
| `git checkout <name>` | Switch to an existing branch |
| `git branch` | List branches (star marks the current one) |
| `git log --oneline` | See history (press `q` to exit) |
| `git diff` | See exactly which lines changed |
| `git restore <file>` | Throw away uncommitted changes to a file |

## Terminal

| Command | What it does |
|---|---|
| `pwd` | Show the folder you are in |
| `ls` | List what is in this folder |
| `cd <folder>` | Go into a folder |
| `cd ..` | Go up one folder |
| Tab key | Finish a file or folder name for you |

## Branch names on our team

| Branch | Use |
|---|---|
| `main` | Stable copy. Changes arrive by pull request only. |
| `dev-yourname` | Your personal working branch. |
| `feat-short-description` | One feature or fix, merged when done. |

## Good commit messages

Say what changed and why, in the present tense.

| Instead of | Write |
|---|---|
| `stuff` | `Add Kavya's crew card` |
| `fix` | `Fix mph conversion in telemetry` |
| `asdf final v2` | `Clamp battery percent to 0-100` |
