from contextlib import closing
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

from .base import ouvrir, initialiser
from .depot import DepotDemandes

app = FastAPI(title="ProManager", version="3.0")

@app.get("/sante")
def sante():
    return {"service": "ProManager", "ok": True}


class Creation(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    titre: str = Field(min_length=5, max_length=120)
    demandeur_id: int = Field(gt=0, strict=True)
    priorite: Literal["Basse", "Normale", "Haute"] = "Normale"

class Affectation(BaseModel):
    model_config = ConfigDict(extra="forbid")
    responsable_id: int = Field(gt=0, strict=True)

class Lecture(BaseModel):
    id: int
    titre: str
    priorite: str
    statut: str
    demandeur: str
    responsable: str | None

def vue(d):
    return Lecture(
        id=d.id, titre=d.titre, priorite=d.priorite,
        statut=d.statut, demandeur=d.demandeur.nom,
        responsable=d.responsable.nom if d.responsable else None
    )

def erreur(exc):
    message = str(exc)
    if message in ("Demande introuvable", "Utilisateur introuvable"):
        return HTTPException(404, message)
    if message == "État enregistré incohérent":
        return HTTPException(500, "Données incohérentes")
    return HTTPException(409, message)

@app.get("/demandes")
def lister() -> list[Lecture]:
    with closing(ouvrir()) as db:
        depot = DepotDemandes(db)
        return [vue(d) for d in depot.lister()]

@app.get("/demandes/{numero}")
def consulter(numero: int) -> Lecture:
    with closing(ouvrir()) as db:
        try:
            return vue(DepotDemandes(db).obtenir(numero))
        except ValueError as exc:
            raise erreur(exc) from exc


@app.post("/demandes", status_code=201)
def creer(donnees: Creation) -> Lecture:
    with closing(ouvrir()) as db:
        depot = DepotDemandes(db)
        try:
            auteur = depot.utilisateur(donnees.demandeur_id)
            d = depot.creer(donnees.titre, auteur, donnees.priorite)
            return vue(d)
        except ValueError as exc:
            raise erreur(exc) from exc


@app.put("/demandes/{numero}/responsable")
def affecter(numero: int, corps: Affectation) -> Lecture:
    with closing(ouvrir()) as db:
        depot = DepotDemandes(db)
        try:
            personne = depot.utilisateur(corps.responsable_id)
            depot.affecter(numero, personne)
            return vue(depot.obtenir(numero))
        except ValueError as exc:
            raise erreur(exc) from exc

@app.post("/demandes/{numero}/cloture")
def cloturer(numero: int) -> Lecture:
    with closing(ouvrir()) as db:
        depot = DepotDemandes(db)
        try:
            depot.cloturer(numero)
            return vue(depot.obtenir(numero))
        except ValueError as exc:
            raise erreur(exc) from exc

@app.get("/", include_in_schema=False)
def accueil():
    return FileResponse(Path(__file__).with_name("index.html"))
        