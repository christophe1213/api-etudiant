from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from typing import List

from models import Etudiant
from database import create_db_and_tables, get_session

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Créer un étudiant
@app.post("/etudiants/", response_model=Etudiant)
def create_etudiant(etudiant: Etudiant, session: Session = Depends(get_session)):
    session.add(etudiant)
    session.commit()
    session.refresh(etudiant)
    return etudiant

# Lire la liste des étudiants
@app.get("/etudiants/", response_model=List[Etudiant])
def read_etudiants(session: Session = Depends(get_session)):
    etudiants = session.exec(select(Etudiant)).all()
    return etudiants

# Lire un étudiant par ID
@app.get("/etudiants/{etudiant_id}", response_model=Etudiant)
def read_etudiant(etudiant_id: int, session: Session = Depends(get_session)):
    etudiant = session.get(Etudiant, etudiant_id)
    if not etudiant:
        raise HTTPException(status_code=404, detail="Étudiant non trouvé")
    return etudiant

# Mettre à jour un étudiant
@app.put("/etudiants/{etudiant_id}", response_model=Etudiant)
def update_etudiant(etudiant_id: int, updated_etudiant: Etudiant, session: Session = Depends(get_session)):
    etudiant = session.get(Etudiant, etudiant_id)
    if not etudiant:
        raise HTTPException(status_code=404, detail="Étudiant non trouvé")
    
    etudiant.nom = updated_etudiant.nom
    etudiant.prenom = updated_etudiant.prenom
    etudiant.email = updated_etudiant.email
    etudiant.age = updated_etudiant.age

    session.add(etudiant)
    session.commit()
    session.refresh(etudiant)
    return etudiant

# Supprimer un étudiant
@app.delete("/etudiants/{etudiant_id}")
def delete_etudiant(etudiant_id: int, session: Session = Depends(get_session)):
    etudiant = session.get(Etudiant, etudiant_id)
    if not etudiant:
        raise HTTPException(status_code=404, detail="Étudiant non trouvé")
    session.delete(etudiant)
    session.commit()
    return {"ok": True}
