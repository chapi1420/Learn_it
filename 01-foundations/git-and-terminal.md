# The Terminal and Git, Every Day

These are the commands I actually type on a normal working day. Each section has the few that matter and a short note on when to use them. At the end there's a 15-minute practice run that uses most of them.

The examples are for **Linux and macOS** (bash or zsh). On Windows, install [Git for Windows](https://git-scm.com/download/win) and use **Git Bash**, or use [WSL](https://learn.microsoft.com/windows/wsl/install), and everything below works the same.

## Contents
1. [The terminal](#the-terminal)
   1. [Where am I and what's here](#where-am-i-and-whats-here)
   2. [Files and folders](#files-and-folders)
   3. [Reading and searching](#reading-and-searching)
   4. [Running programs](#running-programs)
   5. [Pipes and redirects](#pipes-and-redirects)
   6. [Environment variables and PATH](#environment-variables-and-path)
   7. [Shortcuts that save hours](#shortcuts-that-save-hours)
2. [Git](#git)
   1. [How Git thinks](#how-git-thinks)
   2. [One-time setup](#one-time-setup)
   3. [The daily loop](#the-daily-loop)
   4. [Branches and pull requests](#branches-and-pull-requests)
   5. [Looking at history](#looking-at-history)
   6. [Undoing things](#undoing-things)
   7. [.gitignore](#gitignore)
3. [Practice run](#practice-run)
4. [Common mistakes](#common-mistakes)
5. [Resources](#resources)

---

## The terminal

The terminal is a text window where you type a command, press Enter, and read what comes back. Every command has the same shape:

```
command  -options  arguments
ls       -la       projects/
```

### Where am I and what's here

| Command | What it does |
|---|---|
| `pwd` | Print the folder you're in ("print working directory") |
| `ls` | List what's in this folder |
| `ls -la` | List everything, including hidden files (names starting with `.`), with sizes and dates |
| `cd projects` | Go into `projects` |
| `cd ..` | Go up one folder |
| `cd ~` or just `cd` | Go to your home folder |
| `cd -` | Go back to the folder you were just in |

Paths come in two kinds. An **absolute** path starts at the root: `/home/nahom/projects`. A **relative** path starts from where you are: `projects/learn_it`. `.` means "this folder" and `..` means "the folder above".

### Files and folders

| Command | What it does |
|---|---|
| `mkdir notes` | Make a folder |
| `mkdir -p a/b/c` | Make nested folders in one go |
| `touch todo.md` | Create an empty file |
| `cp a.txt b.txt` | Copy a file (`cp -r` for a folder) |
| `mv a.txt notes/` | Move a file. Also how you **rename**: `mv old.txt new.txt` |
| `rm a.txt` | Delete a file (`rm -r` for a folder) |

> **`rm` has no recycle bin.** What you delete is gone. Run `ls` on the same path first so you see exactly what you're about to remove.

### Reading and searching

| Command | What it does |
|---|---|
| `cat file.txt` | Print a whole file |
| `less file.txt` | Scroll through a long file. `q` quits, `/word` searches |
| `head -n 20 file.txt` | First 20 lines. `tail -n 20` for the last 20 |
| `tail -f app.log` | Keep printing new lines as a log file grows. `Ctrl+C` stops |
| `grep -rn "TODO" .` | Find "TODO" in every file under this folder, with line numbers |
| `find . -name "*.py"` | Find files by name |
| `wc -l file.txt` | Count lines |

### Running programs

```bash
python3 script.py           # run a Python file
python3 -m venv .venv       # make a virtual environment for this project
source .venv/bin/activate   # use it (Windows Git Bash: source .venv/Scripts/activate)
pip install requests        # now installs go into .venv, not your whole system
deactivate                  # leave it
```

- `Ctrl+C` stops whatever is running.
- `which python3` shows which program will run when you type `python3`. Useful when the wrong version keeps running.
- `command --help` or `man command` explains a command's options. Read these before searching the web.

### Pipes and redirects

Small commands get powerful when you connect them.

| Symbol | Meaning | Example |
|---|---|---|
| `\|` | Send the output of one command into the next | `history \| grep git` |
| `>` | Write output to a file, **replacing** it | `ls > files.txt` |
| `>>` | **Add** output to the end of a file | `echo "- buy milk" >> todo.md` |
| `&&` | Run the next command only if the first one worked | `mkdir site && cd site` |

### Environment variables and PATH

Environment variables are settings that every program you start can read. Secrets like API keys go here, never in your code.

```bash
echo $HOME                    # print one
export API_KEY="abc123"       # set one for this terminal window only
echo $PATH                    # the folders searched when you type a command name
```

When you type `python3`, the shell looks through each folder in `PATH`, in order, and runs the first `python3` it finds. "Command not found" usually means the program isn't installed or its folder isn't in `PATH`.

To keep a setting after you close the window, add the `export` line to `~/.bashrc` (bash) or `~/.zshrc` (zsh, the macOS default) and open a new terminal.

### Shortcuts that save hours

| Key | What it does |
|---|---|
| `Tab` | Complete a file or command name. Press it twice to see the choices |
| `↑` / `↓` | Walk through commands you ran before |
| `Ctrl+R` | Search your command history: type part of an old command |
| `Ctrl+C` | Stop the running command |
| `Ctrl+L` | Clear the screen |
| `Ctrl+A` / `Ctrl+E` | Jump to the start / end of the line |

---

## Git

### How Git thinks

Git saves **snapshots** of your project, called **commits**. A change moves through three places:

```
 working folder  ──git add──▶  staging area  ──git commit──▶  history
 (files you edit)              (what goes in                  (saved snapshots)
                                the next commit)
                                                  ──git push──▶  GitHub
```

The staging area is what lets you choose: you can edit five files but commit only the two that belong together.

### One-time setup

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"   # the email on your GitHub account
git config --global init.defaultBranch main
```

Your commits only show on your GitHub profile if this email matches one on your account.

### The daily loop

This is 90% of what I do:

```bash
git status                 # what changed? run this constantly
git diff                   # the exact lines that changed
git add notes.md           # stage one file (git add . stages everything here)
git diff --staged          # check what you're about to commit
git commit -m "Add notes on pipes and redirects"
git push                   # send your commits to GitHub
git pull                   # bring in commits from GitHub
```

A good commit message says **what the commit does**, in a few words, like an instruction: "Fix empty list crash in merge sort", not "changes" or "update".

### Branches and pull requests

A branch is a separate line of work. `main` stays working while you try things on your branch.

```bash
git switch -c day-04/git-notes     # create a branch and move onto it
# ...edit, add, commit...
git push -u origin day-04/git-notes   # first push of a new branch; after this, plain git push
```

Then open a **pull request** on GitHub (it shows a "Compare & pull request" button after you push). Write `Closes #14` in the description and the issue closes when the PR merges. After merging:

```bash
git switch main
git pull                           # get the merge
git branch -d day-04/git-notes     # delete the finished branch locally
```

| Command | What it does |
|---|---|
| `git branch` | List your branches. `*` marks the current one |
| `git switch main` | Move to another branch |
| `git merge other-branch` | Bring another branch's commits into the current one |
| `git stash` / `git stash pop` | Put unfinished changes aside, then bring them back |

Every day in this repo follows that loop: issue → branch → commit → pull request → merge. You can see all of them in the [closed pull requests](https://github.com/chapi1420/Learn_it/pulls?q=is%3Apr+is%3Aclosed).

### Looking at history

```bash
git log --oneline              # one line per commit
git log --oneline --graph --all   # with branches drawn as lines
git show 3c2dee8               # what one commit changed
git log -p notes.md            # every change ever made to one file
git blame notes.md             # who last changed each line, and in which commit
```

### Undoing things

Find your situation, then use the command next to it.

| Situation | Command |
|---|---|
| I edited a file and want it back as it was at the last commit | `git restore file.md` (this throws away your edits) |
| I staged a file by mistake | `git restore --staged file.md` (your edits stay) |
| My last commit message has a typo, or I forgot a file. **Not pushed yet** | `git add forgotten.md` then `git commit --amend` |
| Undo my last commit but keep the changes. **Not pushed yet** | `git reset --soft HEAD~1` |
| A commit that's **already pushed** was wrong | `git revert <commit>`: makes a new commit that undoes it |

The rule: **don't rewrite history you've already pushed.** `--amend` and `reset` change commits. If someone else already has those commits, your history and theirs no longer match. `revert` is always safe because it only adds.

### .gitignore

A `.gitignore` file lists what Git should never track: virtual environments, caches, build output and secrets.

```gitignore
.venv/
__pycache__/
.env
*.log
```

If a file is already committed, adding it to `.gitignore` isn't enough. Stop tracking it with `git rm --cached file`, then commit.

---

## Practice run

About 15 minutes. Do it in a throwaway folder, typing every command yourself.

```bash
mkdir -p ~/git-practice && cd ~/git-practice
git init
echo "# Shopping list" > list.md
git status                         # list.md is "untracked"
git add list.md
git commit -m "Start the shopping list"

git switch -c add-fruit
echo "- mangoes" >> list.md
git diff                           # see the new line
git commit -am "Add mangoes"       # -a stages files Git already tracks
git log --oneline --all --graph    # two commits; add-fruit is one ahead of main

git switch main
cat list.md                        # no mangoes on main yet
git merge add-fruit
cat list.md                        # now there are
git branch -d add-fruit

echo "- oops" >> list.md
git restore list.md                # undo the edit
git log --oneline                  # clean history
```

Then do it for real: create an empty repo on GitHub, connect this folder with `git remote add origin <url>` and `git push -u origin main`, and open one pull request from a branch.

## Common mistakes

- **Working on `main` by habit.** Run `git status` before you start. The first line tells you which branch you're on.
- **`git add .` from the wrong folder.** It stages everything under the current folder, including files you didn't mean to commit. Check with `git status` before committing.
- **Committing secrets.** An API key pushed once stays in the history even after you delete the file. Put secrets in `.env`, add `.env` to `.gitignore`, and if a key does leak, cancel it and make a new one.
- **Commits that are too big.** One commit should be one idea. Small commits are easier to review and easier to undo.
- **Panicking at a merge conflict.** Git marks the lines that clash with `<<<<<<<`, `=======` and `>>>>>>>`. Open the file, keep what's right, delete the markers, then `git add` and `git commit`.

## Resources

- [The Missing Semester: The Shell](https://missing.csail.mit.edu/2020/course-shell/) and [Version Control](https://missing.csail.mit.edu/2020/version-control/)
- [Pro Git](https://git-scm.com/book/en/v2), chapters 1–3 cover everything above
- [Learn Git Branching](https://learngitbranching.js.org/): an interactive game that draws your branches as you type
- [Oh Shit, Git!?!](https://ohshitgit.com/): plain-English fixes for when things go wrong
- [GitHub Skills: Introduction to GitHub](https://github.com/skills/introduction-to-github)
