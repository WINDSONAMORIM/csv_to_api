from models.contas_a_pagar import ContasAPagar
from models.rateio import Rateio
from utils.parses import parse_int, parse_brazilian_decimal, parse_brazilian_date, parse_str, parse_bool
from utils.random_id import random_id

def build_rateio(row: dict) -> Rateio:
    return Rateio(
        Id = parse_int(row.get('Id', '')),
        UnidadeId = parse_int(row.get('UnidadeId', '')),
        LinhaServicoId = parse_int(row.get('LinhaServicoId', '')),
        TipoDespesaId = parse_int(row.get('TipoDespesaId', '')),
        Valor = parse_brazilian_decimal(row.get('Valor', ''))
    )
     

def build_constas_a_pagar(row: dict) -> ContasAPagar:
    return ContasAPagar(
        ParceriaId = parse_int(row.get('ParceriaId', '')),
        PrestacaoContaId = parse_int(row.get('PrestacaoContaId', '')),
        FornecedorId = parse_int(row.get('FornecedorId', '')),
        Competencia = parse_brazilian_date(row.get('Competencia', '')),
        DataVencimento = parse_brazilian_date(row.get('DataVencimento', '')),
        DataEmissao = parse_brazilian_date(row.get('DataEmissao', '')),
        NumFatura = parse_str(row.get('NumFatura', '')),
        NFDoc = parse_str(row.get('NFDoc', '')),
        NFDocSerie = parse_str(row.get('NFDocSerie', '')),
        ValorParcela = parse_brazilian_decimal(row.get('ValorParcela', '')),
        ValorTotal = parse_brazilian_decimal(row.get('ValorTotal', '')),
        ParcelaPaga = parse_int(row.get('ParcelaPaga', '')),
        TotalParcelas = parse_int(row.get('TotalParcelas', '')),
        ArquivoNF = parse_str(row.get('ArquivoNF', '')),
        ArquivoNFHash = parse_str(row.get('ArquivoNFHash', '')),
        ArquivoNFExtensao = parse_str(row.get('ArquivoNFExtensao', '')),
        TributoRetido = parse_bool(row.get('TributoRetido', '')),
        IssRetido = parse_int(row.get('IssRetido', '')),
        InssRetido = parse_int(row.get('InssRetido', '')),
        IrrfRetido = parse_int(row.get('IrrfRetido', '')),
        PisPasepRetido = parse_int(row.get('PisPasepRetido', '')),
        CofinsRetido = parse_int(row.get('CofinsRetido', '')),
        CsllRetido = parse_int(row.get('CsllRetido', '')),
        PccRetido = parse_int(row.get('PccRetido', '')),
        NumIdentificador = random_id(),
        Rateios = [build_rateio(row)],
        Observacao = parse_str(row.get('Observação', ''))
    )

def build_data(row: dict) -> dict:
    contas_a_pagar = build_constas_a_pagar(row)
    return contas_a_pagar.dict(by_alias=True, exclude_none=True)