import logging
import requests
import time
    
logging.basicConfig(level=logging.INFO)

class APIClient:
    def __init__(self, base_url: str, api_key: str, timeout: int = 10):
        self.base_url = base_url
        self.api_key = api_key
        self.timeout = timeout

    def _headers(self):
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }    

    def post(self, endpoint: str, data: dict, max_retries: int = 3) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        for attempt in range(max_retries):
            try:
                response = requests.post(
                    url, 
                    json=data, 
                    headers=self._headers(),
                    timeout=self.timeout
                )

                response.raise_for_status()
                return response
            
            except requests.exceptions.HTTPError as e:
                logging.error(f"HTTP {e.response.status_code} - {e}")
                logging.error(f"Corpo da resposta: {e.response.text}")
                raise

            except requests.exceptions.RequestException as e:
                msg = f"Tentativa {attempt + 1}/{max_retries} falhou: {e}"
                
                if attempt < max_retries - 1:
                    logging.warning(msg)
                    time.sleep(2 ** attempt)
                else:
                    logging.error(msg)
                    raise

