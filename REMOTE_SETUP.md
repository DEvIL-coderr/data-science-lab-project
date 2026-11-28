# Publish this project to GitHub

The connected GitHub account is `DEvIL-coderr`. Create a **new empty public repository** named `data-science-lab-project` under that account (do not add a README, license or .gitignore during creation). If GitHub CLI (`gh`) is installed and logged in on your computer, use this one command in PowerShell from the extracted project folder:

```powershell
gh repo create DEvIL-coderr/data-science-lab-project --public --source=. --remote=origin --push
```

Or create the empty repo in GitHub first, then run:

```powershell
git init -b main
git add .
git commit -m "Add data science lab analysis project"
git remote add origin https://github.com/DEvIL-coderr/data-science-lab-project.git
git push -u origin main
```

After the push, your submission link will be:

`https://github.com/DEvIL-coderr/data-science-lab-project`

The GitHub connector available in this workspace can update existing repositories but does not expose a create-new-repository action, so this one-time empty-repository creation step must be completed in GitHub before the push.
