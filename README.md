# Desafio b2bFLOW — Disparo de Mensagens via WhatsApp

Solução em Python que lê contatos cadastrados no **Supabase** e envia mensagens personalizadas via **Z-API** (WhatsApp).

Mensagem enviada:
> *"Olá, \<nome_contato\> tudo bem com você?"*

---

## Arquitetura

O projeto segue **arquitetura em camadas** com separação clara de responsabilidades:

```
src/
├── config/          # Carregamento e validação de variáveis de ambiente
├── models/          # Modelos de dados (dataclasses com validação)
├── repositories/    # Acesso a dados (Supabase)
├── services/        # Lógica de negócio (contatos + envio Z-API)
└── utils/           # Utilitários (logging estruturado)
```

| Camada         | Responsabilidade                                           |
|:---------------|:-----------------------------------------------------------|
| `config`       | Carrega `.env` e valida variáveis obrigatórias             |
| `models`       | Define `Contact` e `MessageResult` com validação de dados  |
| `repositories` | Consulta o Supabase (fetch com limit)                      |
| `services`     | Filtra contatos válidos + envia via Z-API com retry        |
| `utils`        | Logger colorido com timestamp                              |

---

## Diferenciais técnicos

- **Retry com backoff exponencial** — reenvio automático em caso de falha (até 3 tentativas)
- **Rate-limiting** — intervalo entre envios para respeitar limites da Z-API
- **Validação de dados** — telefones e nomes são validados antes do envio
- **Normalização de telefone** — adiciona prefixo `55` automaticamente quando ausente
- **Relatório de envio** — resumo visual no terminal com status de cada contato
- **Logging estruturado** — colorido, com timestamp e nível de severidade
- **Type hints** — tipagem estática em todo o código
- **Configuração flexível** — `MAX_CONTACTS` e `SUPABASE_TABLE` configuráveis via `.env`

---

## Pré-requisitos

- Python 3.10+
- Conta no [Supabase](https://supabase.com) (plano gratuito)
- Conta na [Z-API](https://z-api.io) (plano gratuito)

---

## Setup rápido

### 1. Clonar o repositório

```bash
git clone https://github.com/Michelangelo-Costa/Desafio_b2bFLOW.git
cd Desafio_b2bFLOW
```

### 2. Criar ambiente virtual e instalar dependências

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

### 3. Configurar variáveis de ambiente

```bash
cp .env.example .env
```

Edite o `.env` com suas credenciais:

```env
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=eyJhbGciOi...
SUPABASE_TABLE=contacts

ZAPI_INSTANCE_ID=123456
ZAPI_TOKEN=seu-token-aqui
ZAPI_CLIENT_TOKEN=seu-client-token-aqui

MAX_CONTACTS=3
```

### 4. Configurar o banco de dados

Siga o guia: [docs/SUPABASE_SETUP.md](docs/SUPABASE_SETUP.md)

**SQL rápido** (execute no SQL Editor do Supabase):

```sql
CREATE TABLE contacts (
    id      BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name    TEXT NOT NULL,
    phone   TEXT NOT NULL
);

INSERT INTO contacts (name, phone) VALUES
    ('Marcelo Baldi',  '5511999999999'),
    ('João Silva',     '5521988888888'),
    ('Ana Souza',      '5531977777777');
```

### 5. Configurar a Z-API

Siga o guia: [docs/ZAPI_SETUP.md](docs/ZAPI_SETUP.md)

### 6. Executar

```bash
python main.py
```

---

## Exemplo de saída

```
10:30:01 | INFO     | main | Iniciando disparo de mensagens — Desafio b2bFLOW
10:30:02 | INFO     | repositories | Buscando até 3 contatos na tabela 'contacts'...
10:30:02 | INFO     | repositories | Contatos retornados: 3
10:30:02 | INFO     | services     | Contatos válidos para envio: 3
10:30:02 | INFO     | services     | --- Contato 1/3 ---
10:30:03 | INFO     | services     | Mensagem enviada com sucesso para Marcelo Baldi
...

==================================================
  RELATÓRIO DE ENVIO
==================================================
  Marcelo Baldi       | 5511999999999 | OK    | Enviado
  João Silva          | 5521988888888 | OK    | Enviado
  Ana Souza           | 5531977777777 | OK    | Enviado
--------------------------------------------------
  Total: 3  |  Enviados: 3  |  Falhas: 0
==================================================
```

---

## Testes

O projeto inclui testes automatizados com **pytest**:

```bash
python -m pytest tests/ -v
```

```
tests/test_contact.py::TestPhoneNormalization::test_adds_country_code       PASSED
tests/test_contact.py::TestPhoneNormalization::test_keeps_country_code      PASSED
tests/test_contact.py::TestPhoneNormalization::test_strips_non_digits       PASSED
tests/test_contact.py::TestGreetingMessage::test_formats_with_contact_name  PASSED
tests/test_contact.py::TestContactValidation::test_valid_contact            PASSED
tests/test_contact.py::TestContactValidation::test_invalid_empty_name      PASSED
tests/test_contact_service.py::TestContactService::test_returns_valid       PASSED
tests/test_contact_service.py::TestContactService::test_filters_invalid     PASSED
...
13 passed in 0.60s
```

---

## Estrutura completa do projeto

```
Desafio_b2bFLOW/
├── main.py                  # Ponto de entrada
├── requirements.txt         # Dependências
├── .env.example             # Template de variáveis de ambiente
├── .gitignore
├── docs/
│   ├── SUPABASE_SETUP.md    # Guia de configuração do Supabase
│   └── ZAPI_SETUP.md        # Guia de configuração da Z-API
├── tests/
│   ├── test_contact.py      # Testes do modelo de contato
│   └── test_contact_service.py  # Testes do serviço de contatos
└── src/
    ├── config/
    │   └── settings.py      # Carregamento e validação do .env
    ├── models/
    │   └── contact.py       # Dataclasses Contact e MessageResult
    ├── repositories/
    │   └── contact_repository.py   # Acesso ao Supabase
    ├── services/
    │   ├── contact_service.py      # Lógica de negócio dos contatos
    │   └── messaging_service.py    # Integração Z-API com retry
    └── utils/
        └── logger.py        # Logger colorido e estruturado
```

---

## Tecnologias

| Tecnologia     | Uso                                      |
|:---------------|:-----------------------------------------|
| Python 3.10+   | Linguagem principal                      |
| Supabase       | Banco de dados (PostgreSQL gerenciado)   |
| Z-API          | Envio de mensagens via WhatsApp          |
| httpx          | Cliente HTTP moderno com async support   |
| python-dotenv  | Gerenciamento de variáveis de ambiente   |
| pytest         | Testes automatizados                     |
