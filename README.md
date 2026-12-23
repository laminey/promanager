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
git push origin main

git add modeles.py gestionnaire.py app_v1.py verification_v1.py
git diff --staged
git commit -m "Structurer ProManager en objets et vérifier les statuts"
git switch main
git merge refonte-poo
git log --oneline --graph --all
git status
git push origin main

git add promanager/ requirements.txt README.md
git diff --staged
git commit -m "Structurer ProManager Package et modules:CRUD et transactions"
git switch main
git merge persistance-v2
git log --oneline --graph --all
git status
git push origin main
