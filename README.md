git --version
git init -b main
git config user.name "Prénom Nom"
git config user.email "adresse@example.com"
git status

git add app.py README.md .gitignore
git diff --staged
git commit -m "Enregistrer ProManager V0 console"
git log --oneline
git status