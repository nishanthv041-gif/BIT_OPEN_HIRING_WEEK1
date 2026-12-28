# Day 2 Git Notes

## Environment verified

- Git version: `2.55.0.windows.4`
- Configured username: `Nishanth`
- Configured email: `nishanthv041@gmail.com`
- Repository root for this challenge session: `C:\Users\rpnis`
- The challenge project is currently visible under that repository/worktree as `OneDrive\Desktop\BIT_OPEN_HIRING_WEEK1`.

Git configuration is environment/user configuration. Repositories can override values locally. Do not change or expose credentials for this task.

## Repository concepts

- **Repository:** project directory tracked by Git.
- **Working tree:** current project files.
- **Staging area/index:** changes selected for the next commit.
- **Commit:** saved snapshot with a message and unique identifier.
- **Branch:** movable line of development.
- **Remote:** hosted copy, such as GitHub, referenced by a name such as `origin`.
- **Status:** changes in the working tree and staging area.
- **Log:** commit history.

## Basic commands

```powershell
git --version
git config --global --list
git status
git add <file-or-folder>
git diff --cached
git commit -m "Descriptive message"
git log --oneline
git log --oneline --decorate
git remote -v
git branch
```

To stage all project changes:

```powershell
git add .
git status
git commit -m "Complete Day 2 practical activities"
git log --oneline -5
```

Do not run `git add .` blindly if unrelated or sensitive files are present. Review `git status` first.

## Challenge project status note

The challenge folder is inside a parent Git worktree in this environment. The parent worktree already contains many unrelated entries and reported an existing parent-level status with unrelated changes. During this task, verify and stage only the challenge's `DAY_2` files if committing is later requested.

No commit or push was made. No push to GitHub was performed.