# Git Commands Guide (By Phases)

## Phase 1: Setup & Configuration
| Command | What It Does | Example |
|---|---|---|
| `git config --global user.name "Name"` | Set your Git username | `git config --global user.name "MlvPrasad"` |
| `git config --global user.email "email"` | Set your Git email | `git config --global user.email "you@email.com"` |
| `git config --list` | View all current Git settings | `git config --list` |
| `git --version` | Check installed Git version | `git --version` |

## Phase 2: Start a Repository
| Command | What It Does | Example |
|---|---|---|
| `git init` | Initialize a new local repo | `git init` |
| `git clone <url>` | Download a remote repo locally | `git clone https://github.com/MlvPrasadOfficial/API.git` |
| `git remote -v` | List connected remote URLs | `git remote -v` |
| `git remote add origin <url>` | Link local repo to a remote repo | `git remote add origin https://github.com/user/repo.git` |

## Phase 3: Daily Workflow (Track, Stage, Commit)
| Command | What It Does | Example |
|---|---|---|
| `git status` | Show changed, staged, and untracked files | `git status` |
| `git diff` | Show unstaged line-by-line changes | `git diff` |
| `git diff --staged` | Show staged changes before commit | `git diff --staged` |
| `git add <file>` | Stage a specific file | `git add main.py` |
| `git add .` | Stage all changes (respects `.gitignore`) | `git add .` |
| `git commit -m "msg"` | Save staged changes as a snapshot | `git commit -m "M1"` |
| `git commit --amend -m "msg"` | Edit the last commit message | `git commit --amend -m "M1"` |

## Phase 4: Sync with GitHub (Remote)
| Command | What It Does | Example |
|---|---|---|
| `git push` | Upload commits to tracked branch | `git push` |
| `git push -u origin <branch>` | First push & set upstream tracking | `git push -u origin main` |
| `git pull` | Fetch + merge latest remote changes | `git pull` |
| `git fetch` | Download remote info without merging | `git fetch origin` |

## Phase 5: Branching & Merging
| Command | What It Does | Example |
|---|---|---|
| `git branch` | List local branches | `git branch` |
| `git branch <name>` | Create a new branch | `git branch feature/auth` |
| `git switch <name>` | Switch to an existing branch | `git switch feature/auth` |
| `git switch -c <name>` | Create and switch to a new branch | `git switch -c feature/auth` |
| `git merge <branch>` | Merge another branch into current branch | `git merge feature/auth` |
| `git branch -d <name>` | Delete a merged local branch | `git branch -d feature/auth` |
| `git branch -D <name>` | Force-delete an unmerged branch | `git branch -D old-branch` |

## Phase 6: Inspect History
| Command | What It Does | Example |
|---|---|---|
| `git log` | View full commit history | `git log` |
| `git log --oneline` | Compact one-line commit history | `git log --oneline` |
| `git log --oneline --graph --all` | Visual branch/merge graph | `git log --oneline --graph --all` |
| `git show <commit>` | View details & diff of one commit | `git show 76b3394` |

## Phase 7: Undo, Fix & Stash
| Command | What It Does | Example |
|---|---|---|
| `git restore <file>` | Discard unstaged edits in a file | `git restore main.py` |
| `git restore --staged <file>` | Unstage a file (keep edits) | `git restore --staged main.py` |
| `git stash` | Temporarily save uncommitted changes | `git stash` |
| `git stash pop` | Re-apply and remove latest stash | `git stash pop` |
| `git revert <commit>` | Safely undo a commit via a new commit | `git revert 76b3394` |
| `git reset --soft HEAD~1` | Undo last commit, keep changes staged | `git reset --soft HEAD~1` |
| `git reset --hard HEAD~1` | Undo last commit & **delete** changes | `git reset --hard HEAD~1` |

## Phase 8: Clean Up & Advanced
| Command | What It Does | Example |
|---|---|---|
| `git rm --cached <file>` | Stop tracking a file (keep locally) | `git rm --cached .env` |
| `git rebase <branch>` | Reapply commits on top of another branch | `git rebase main` |
| `git cherry-pick <commit>` | Copy one specific commit to current branch | `git cherry-pick 76b3394` |
| `git tag <name>` | Mark a release/milestone commit | `git tag v1.0.0` |
| `git push origin --tags` | Push tags to remote | `git push origin --tags` |

## Quick Workflow Cheat Sheet
```bash
git status            # 1. Check what changed
git add .             # 2. Stage changes
git commit -m "M2"    # 3. Commit snapshot
git push              # 4. Upload to GitHub
```
