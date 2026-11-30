![Git Workshop: Launch the Pod](images/banner.png)

# 🚄 Git Workshop: Launch the Pod

Welcome to Cornell Hyperloop, **Awan, Emily, Kavya and Aaron**!

Every schematic, board layout and line of code on this team lives in Git. Today you will learn the one loop you will repeat all year: **branch → commit → push → pull request → merge**.

The pod in this folder has four empty seats. It only launches when all four of you have merged your own pull request. No pressure. 😄

| | |
|---|---|
| **Time** | About 60 to 75 minutes |
| **You need** | A laptop, a [GitHub account](https://github.com/signup), [Git](https://git-scm.com/install) and [Python 3](https://www.python.org/downloads/) |
| **Slides** | [`slides/Git_Workshop_Launch_the_Pod.pptx`](slides/Git_Workshop_Launch_the_Pod.pptx) |
| **Quick reference** | [`CHEATSHEET.md`](CHEATSHEET.md) |
| **Running the session?** | [`FACILITATOR.md`](FACILITATOR.md) |

## The crew

| Seat | Crew member | Your file | Review buddy |
|:---:|---|---|---|
| 1 | Awan Awan | `crew/awan.py` | Emily |
| 2 | Emily Fu | `crew/emily.py` | Awan |
| 3 | Kavya Singh | `crew/kavya.py` | Aaron |
| 4 | Aaron Alexander | `crew/aaron.py` | Kavya |

Your **review buddy** reads and approves your pull request, and you do the same for theirs.

## The big picture

Git keeps your work in four places. Three commands move it forward, one brings your teammates' work back.

![Where your work lives: working folder, staging area, local repo, GitHub](images/where-your-work-lives.png)

You never work directly on `main`. You make your own branch, commit there, and ask for a review.

![A branch leaves main, collects commits, and merges back through a pull request](images/branch-flow.png)

---

## Mission 0: Pre-flight checks ✅

Open a terminal. On macOS or Linux that is the **Terminal** app. On Windows use **Git Bash** (it comes with Git) or **PowerShell**.

```bash
git --version
python --version
```

Both should print a version number. If `python` is not found, try `python3` (or `py` on Windows) and use that for the rest of the workshop.

Now tell Git who you are. This name goes on every commit you make:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@cornell.edu"
```

Use the same email as your GitHub account. More help: [GitHub's guide to setting up Git](https://docs.github.com/en/get-started/git-basics/set-up-git).

- [ ] `git --version` works
- [ ] `python --version` works
- [ ] A lead has added your GitHub username to the repo

## Mission 1: Clone the repo and look around 🛰️

First move to a sensible place, like your Documents folder. Then download the team repo:

```bash
cd Documents
git clone https://github.com/WesP10/electrical.git
cd electrical
cd git-workshop
ls
```

You should see `README.md`, `launch.py`, `telemetry.py` and a `crew` folder. Now try the launch:

```bash
python launch.py
```

![The launch board with four seats waiting](images/terminal-on-hold.png)

Launch on hold. Four seats, zero ready. Let's fix yours.

> **Lost?** Run `pwd` to see which folder you are in. Most errors today come from being in the wrong folder.

## Mission 2: Make your own branch 🌿

```bash
git checkout -b dev-yourname
git branch
```

Replace `yourname` with your first name or NetID, for example `dev-emily`. `git branch` lists your branches and puts a star next to the one you are on.

- [ ] The star is next to `dev-yourname`, not `main`

## Mission 3: Fill in your crew card ✏️

Open the folder in an editor. If you have [VS Code](https://code.visualstudio.com/), run `code .` from the terminal.

Open **your** file in the `crew` folder (see the table above) and replace every `"TODO"`:

```python
GITHUB = "octocat"
SUBTEAM = "ECC"
CALLSIGN = "Maglev"
FUN_FACT = "I have never lost a game of Mario Kart."
```

Save the file and run the launch again:

```bash
python launch.py
```

- [ ] Your seat says `READY`

## Mission 4: Commit and push 📦

Ask Git what changed. Do this often. It is the most useful command you will learn today.

```bash
git status
```

Your crew file shows up in red: changed, but not staged. Stage it, snapshot it, and send it to GitHub:

```bash
git add crew/yourname.py
git status
git commit -m "Add Emily's crew card"
git push -u origin dev-yourname
```

Write the commit message in your own words: what changed, and why. The `-u` links your branch to GitHub, so next time plain `git push` is enough.

The first push may open a browser window asking you to sign in to GitHub. That is normal.

- [ ] `git status` says "nothing to commit, working tree clean"

## Mission 5: Open a pull request and review your buddy 🤝

1. Go to [github.com/WesP10/electrical](https://github.com/WesP10/electrical). A yellow banner shows your branch. Click **Compare & pull request**.
2. Give it a title, and describe what you changed in a sentence.
3. On the right, under **Reviewers**, add your review buddy. Click **Create pull request**.
4. Open your buddy's pull request under the [Pull requests tab](https://github.com/WesP10/electrical/pulls). Click **Files changed**, leave at least one comment (their fun fact deserves a reaction), then **Review changes → Approve**.
5. Once yours is approved, click **Merge pull request**.

Comments on a pull request are normal, not criticism. Everyone on the team gets them, including the leads.

- [ ] Your pull request is merged
- [ ] You approved your buddy's pull request

## Mission 6: Pull and launch 🚀

Your laptop still has the old `main`. Switch back to it and bring down everyone's merged work:

```bash
git checkout main
git pull
python launch.py
```

When all four pull requests are merged and pulled, the pod launches. If a seat is still `WAITING`, go help that teammate, then `git pull` again.

---

## Bonus mission A: Bug hunt 🐛

`telemetry.py` has four functions and four bugs. One has your name on it.

```bash
git checkout main
git pull
git checkout -b feat-fix-yourfunction
python check_telemetry.py
```

Read the docstring of your function, fix the bug, and run the check again until yours says `PASS`. Then repeat the loop from Missions 4 and 5: `git add`, `git commit`, `git push -u origin feat-fix-yourfunction`, open a pull request, get a review, merge.

All four of you are editing the same file here. Because you each change a different part of it, Git merges all four fixes without complaint. Fix all four and the pod gets faster.

## Bonus mission B: A merge conflict, on purpose 💥

Now for what happens when two people change the **same line**. Everyone does this at once:

```bash
git checkout main
git pull
git checkout -b feat-name-the-pod
```

Open `pod_config.py`, change `POD_NAME` to the name you think the pod deserves, then commit, push and open a pull request.

The first pull request merges fine. Everyone else will see **"This branch has conflicts"**. To fix it on your laptop:

```bash
git fetch origin
git merge origin/main
```

Git stops and marks the collision inside the file:

```text
<<<<<<< HEAD
POD_NAME = "Tube Snake"
=======
POD_NAME = "Big Red Bullet"
>>>>>>> origin/main
```

The top half is yours, the bottom half is what is on `main`. Talk to your teammates and agree on one name. Then delete the three marker lines, leave the single line you agreed on, and finish the merge:

```bash
git add pod_config.py
git commit -m "Resolve pod name conflict"
git push
```

A merge conflict is not an error. It is Git asking a question it cannot answer by itself. More detail: [resolving a merge conflict on the command line](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line).

---

## When something goes wrong 🧯

| Problem | Fix |
|---|---|
| `No such file or directory` | You are in the wrong folder. Run `pwd`, then `cd` into `electrical/git-workshop`. |
| `python` not found | Try `python3`, or `py` on Windows. |
| Push says `Permission denied` or `403` | You have not been added to the repo yet. Send a lead your GitHub username. |
| You committed on `main` by accident | Don't push. Run `git checkout -b dev-yourname`. Your commit comes with you. Then grab a lead. |
| Stuck in a strange text screen after `git commit` | That is the Vim editor. Type `:wq` and press Enter. Next time use `-m "message"`. |
| `git log` won't exit | Press `q`. |
| Anything else | Run `git status` and read what it says. It usually tells you the next command. |

## Three habits to keep 🧠

1. **Never work on `main`.** Make a branch, then open a pull request.
2. **Commit small, commit often.** Small snapshots with clear messages are easy to review and undo.
3. **Pull before you start.** Run `git pull` so you begin from the team's latest work.

## Keep learning 🔗

- [Learn Git Branching](https://learngitbranching.js.org/): a visual, in-browser game for branches and merges. Best next step.
- [Oh My Git!](https://ohmygit.org/): an open source game that teaches Git with playing cards.
- [GitHub Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world): GitHub's own ten-minute pull request tutorial.
- [GitHub Git cheat sheet (PDF)](https://education.github.com/git-cheat-sheet-education.pdf): one page to print or pin.
- [Pro Git](https://git-scm.com/book/en/v2): the free, complete book for when you want to know why.

Stuck later? Ask in Slack or grab any current member. Everyone has broken a repo once.
