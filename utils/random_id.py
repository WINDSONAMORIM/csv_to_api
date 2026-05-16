from datetime import date
import secrets

_contador_id = 0

def random_id() -> str:
    global _contador_id
    _contador_id += 1
    hoje = date.today()
    rand_hex = secrets.token_hex(3).upper()
    return f"{hoje.year}{hoje.month:02d}{hoje.day:02d}-{rand_hex}"