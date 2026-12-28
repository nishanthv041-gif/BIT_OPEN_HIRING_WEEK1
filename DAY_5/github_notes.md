# Git and GitHub Notes

## Git basics

Git tracks project changes locally. A repository contains a working tree, staging area, commits and optional remotes.

## Repository creation

```powershell
git init
git status
git branch
```

This project already has a local repository initialized.

## Add and commit

```powershell
git add .
git diff --cached --check
git status
git commit -m "Descriptive commit message"
git log --oneline
```

Review staged files carefully before committing. Do not stage passwords, tokens or `.env` files.

## GitHub upload procedure

1. Create an empty GitHub repository if one is not already available.
2. Confirm the remote URL supplied for that repository.
3. Add the remote: `git remote add origin <repository-url>`
4. Push only with approval: `git push -u origin main`
5. Verify the pushed commit in GitHub.

Target remote configured for this repository:

- Repository URL: `https://github.com/nishanthv041-gif/BIT_OPEN_HIRING_WEEK1.git`
- Web URL: `https://github.com/nishanthv041-gif/BIT_OPEN_HIRING_WEEK1`
- Branch: `main`
