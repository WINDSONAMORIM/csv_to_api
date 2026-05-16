from pydantic import BaseModel
from models.rateio import Rateio

class ContasAPagar(BaseModel):
  ParceriaId: int
  PrestacaoContaId: int
  FornecedorId: int
  Competencia: str
  DataVencimento: str
  DataEmissao: str
  NumFatura: str
  NFDoc: str
  NFDocSerie: str
  ValorParcela: int
  ValorTotal: int
  ParcelaPaga: int
  TotalParcelas: int
  ArquivoNF: str
  ArquivoNFHash: str
  ArquivoNFExtensao: str
  TributoRetido: bool
  IssRetido: int
  InssRetido: int
  IrrfRetido: int
  PisPasepRetido: int
  CofinsRetido: int
  CsllRetido: int
  PccRetido: int
  NumIdentificador: str
  Rateios: list[Rateio]
  Observacao: str
    