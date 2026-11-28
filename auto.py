from pydantic import BaseModel
class Auto(BaseModel):
    marca: str
    modello: str
    anno: int
    prezzo: float

    def getmarca(self):
        return self.marca
    def getmodello(self):
        return self.modello
    def getanno(self):
        return self.anno
    def getprezzo(self):
        return self.prezzo