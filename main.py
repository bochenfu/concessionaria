from dao import inserisci_auto, leggi_automobili,modifica_auto, elimina_auto
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from auto import Auto

app = FastAPI()

@app.get("/automobili")
def get_automobili():
    return leggi_automobili()

@app.post("/auto")
def create_auto(auto: Auto):
    return inserisci_auto(
        auto.marca,
        auto.modello,
        auto.anno,
        auto.prezzo
    )

@app.put("/auto/{id}")
def update_auto(id: int, auto: Auto):
    risultato = modifica_auto(id, auto.marca, auto.modello, auto.anno, auto.prezzo)
    if risultato == 0:
        raise HTTPException(
            status_code=404,
            detail="Auto non trovato"
        )
    return {"message": "Auto modificato con successo"}

@app.delete("/auto/{id}")
def delete_auto(id: int):
    risultato = elimina_auto(id)
    if risultato == 0:
        raise HTTPException(
            status_code=404,
            detail="Auto non trovato"
        )
    return {"message": "Auto eliminato con successo"}