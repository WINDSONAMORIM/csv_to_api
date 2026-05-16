import os
import json
import logging
import argparse

from api.client import APIClient
from services.read_csv import read_csv
from services.builder import build_data

from dotenv import load_dotenv

from utils.exceptions import AppError

logging.basicConfig(level=logging.INFO)

def main():
    load_dotenv()
    
    parser = argparse.ArgumentParser(description='Importa CSV para API Conta a Pagar')
    parser.add_argument('--csv', required=True, help='test.csv')
    parser.add_argument('--api-url', help='Override da URL da API')
    parser.add_argument('--api-key', help='Override da chave de API')
    parser.add_argument('--dry-run', action='store_true', help='Apenas exibe JSONs sem enviar')
  
    args = parser.parse_args()

    try:
        api_url = args.api_url or os.getenv("API_URL")
        api_key = args.api_key or os.getenv("API_KEY")
        endpoint = os.getenv("ENDPOINT_CONTAS_A_PAGAR")
        
        if not api_url or not api_key:
            raise AppError("API_URL e API_KEY devem ser fornecidos via variáveis de ambiente ou argumentos")

        logging.info(f"Lendo CSV: {args.csv}")
        logging.info(f"API URL: {api_url}")
        logging.info(f"API Key: {api_key}")
        
        rows = read_csv(args.csv)
        
        total = len(rows)
        success = 0

        client = APIClient(base_url = api_url, api_key = api_key)

        for i, row in enumerate(rows, 1):
            try:
                data = build_data(row).model_dump()
                if args.dry_run:
                    print(json.dumps(data, ensure_ascii=False, indent=2))
                    print('-' * 80)
                else:
                    resp = client.post(endpoint=endpoint, data=data)
                    logging.info(f"Linha {i}: status {resp.status_code}")
                success += 1

            except AppError as e:
                print(f"❌ {e}")
                exit(1)

        print(f"Concluído: {success}/{total} linhas processadas com sucesso.")

    except AppError as e:
        print(f"❌ {e}")
        exit(1)

    except Exception as e:
        print(f"Erro inesperado: {e}")
        exit(1)

if __name__ == "__main__":
    main()