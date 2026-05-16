import logging
from datetime import datetime, date

def is_not_empty(value: str) -> bool:    
    return value is not None and value.strip() != ''

def parse_str(val: str, default: str = '') -> str:
    if not is_not_empty(val):
        return default
    return val.strip()

def parse_brazilian_decimal(valor: str, default: float = 0.0) -> float:
    if not is_not_empty(valor):
        return default

    try:
        return float(valor.strip().replace('.', ' ').replace(',', '.'))
    except ValueError:
        logging.warning(f"Valor decimal inválido '{valor}' -> {default}")
        return default

def parse_brazilian_date(data: str, default: str = '') -> str:
    if not is_not_empty(data):
        return default

    data = data.strip()

    try:
        dt = datetime.strptime(data, '%d/%m/%Y')
        return dt.strftime('%Y-%m-%dT00:00:00')
    except ValueError as e:
        logging.warning(f"Formato de data inválido '{data}': {e}")
        return default   

def parse_int(val: str, default: int = 0) -> int:
    if not is_not_empty(val):
        return default
    
    try:
        return int(val.strip().replace('.', ''))
    
    except ValueError:
        logging.warning(f"Valor não inteiro '{val}' -> {default}")
        return default     
    
def parse_bool(val: str, default: bool = False) -> bool:
    if not is_not_empty(val):
        return default
    s = parse_str(val).lower()
    return s == 'true'    