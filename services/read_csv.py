import csv
import logging

from utils.exceptions import CSVReadError

def read_csv(path: str):
    try:
        with open(path, 'r', encoding='utf-8-sig') as file:
            reader = csv.DictReader(file, delimiter=';')
            return list(reader)

    except FileNotFoundError:
        raise CSVReadError(f"Arquivo não encontrado: {path}")

    except Exception as e:
        raise CSVReadError(f"Erro ao ler CSV: {e}")

    if not rows:
        raise CSVReadError("CSV vazio ou sem dados")