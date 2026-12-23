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

git add modeles.py gestionnaire.py app_v1.py verification_v1.py
git diff --staged
git commit -m "Structurer ProManager en objets et vérifier les statuts"
git switch main
git merge refonte-poo
git log --oneline --graph --all
git status

git add promanager/ requirements.txt README.md
git diff --staged
git commit -m "Structurer ProManager Package et modules:CRUD et transactions"
git switch main
git push origin persistance-v2
git log --oneline --graph --all
git status



git status
git switch -c api-v3
python --version
python -m pip install "fastapi>=0.115,<1" "pydantic>=2,<3" uvicorn
python -m promanager.console
.....
git status
python -m pip freeze > requirements.txt
git add promanager/api.py promanager/index.html README.md requirements.txt
git diff --cached
git commit -m "V3 : API des demandes et page de suivi"
git push origin api-v3
git status
