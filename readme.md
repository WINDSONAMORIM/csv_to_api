CSV to API

Ferramenta de ingestão de dados que processa arquivo CSV e envia registros para APIs REST de forma automatizada.

Sobre o projeto

Este projeto foi desenvolvido para automatizar o envio de aproximadamente 400 lançamentos financeiros que antes eram realizados manualmente.

A solução reduziu significativamente o tempo operacional, permitindo o envio em lote via CSV para a API do sistema, garantindo consistência e reduzindo erros humanos.

Funcionalidades

Leitura de arquivos CSV (com suporte a delimitador `;`)
Parsing de formatos brasileiros:
Datas (`dd/MM/yyyy`)
Decimais (`1.234,56`)
Validação de dados com Pydantic
Retry automático com backoff exponencial
Tratamento de erros centralizado
Configuração via variáveis de ambiente (.env)
Modo `dry-run` para simulação

Estrutura do projeto

csv_to_api/
│
├── api/ # Cliente HTTP (requests)
├── models/ # Modelos Pydantic
├── services/ # Regras de negócio (CSV, builder)
├── utils/ # Funções auxiliares (parsers, exceptions)
├── main.py # Ponto de entrada
├── .env # Variáveis de ambiente
└── requirements.txt

Tecnologias

Python 3.x
Pydantic
Requests
python-dotenv

Configuração

1. Clone o projeto

git clone https://github.com/WINDSONAMORIM/csv_to_api.git
cd csv_to_api

API_URL=https://sua-api.com
API_KEY=seu_token_aqui
ENDPOINT_CONTAS_A_PAGAR=v1/ContaAPagar

Uso
Execução normal
python main.py --csv arquivo.csv
Modo simulação (sem enviar para API)
python main.py --csv arquivo.csv --dry-run

2. Instale as dependências
pip install -r requirements.txt
3. Configure o .env

Crie um arquivo .env na raiz:

API_URL=https://sua-api.com
API_KEY=seu_token_aqui
ENDPOINT_CONTAS_A_PAGAR=v1/ContaAPagar

Uso
Execução normal
python main.py --csv arquivo.csv
Modo simulação (sem enviar para API)
python main.py --csv arquivo.csv --dry-run
Exemplo de fluxo
Leitura do CSV
Parsing e validação
Montagem do payload
Envio para API
Tratamento de erros

Tratamento de erros

O sistema possui tratamento de erros customizado para:

Arquivo não encontrado
CSV inválido
Erros de rede
Respostas inválidas da API

Diferenciais
Código modular e organizado por camadas
Separação clara de responsabilidades
Pronto para escalar (paralelismo e batch)
Estrutura semelhante a aplicações backend reais

Impacto

Redução de horas de trabalho manual
Aumento de produtividade
Redução de erros humanos

Próximas melhorias

Upload de arquivos (ex: nota fiscal) por requisição
Suporte a envio multipart/form-data
Processamento de arquivos temporários