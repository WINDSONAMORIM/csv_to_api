from pydantic import BaseModel

class Rateio(BaseModel):
    Id: int
    UnidadeId: int
    LinhaServicoId: int
    TipoDespesaId: int
    Valor: float