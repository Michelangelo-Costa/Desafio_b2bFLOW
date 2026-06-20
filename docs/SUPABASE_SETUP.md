# Configuração do Supabase

Guia passo a passo para configurar o banco de dados no Supabase.

---

## 1. Criar conta e projeto

1. Acesse [supabase.com](https://supabase.com) e crie uma conta gratuita.
2. Clique em **"New Project"**.
3. Preencha:
   - **Name**: `desafio-b2bflow` (ou o nome que preferir)
   - **Database Password**: anote a senha (não será usada diretamente, mas guarde)
   - **Region**: `South America (São Paulo)` — menor latência
4. Aguarde o projeto ser provisionado (~2 minutos).

---

## 2. Obter credenciais

Após o projeto ser criado:

1. Vá em **Settings** (engrenagem) → **API**.
2. Copie:
   - **Project URL** → será o `SUPABASE_URL` no `.env`
   - **anon public key** (em "Project API keys") → será o `SUPABASE_KEY` no `.env`

---

## 3. Criar a tabela `contacts`

Vá em **SQL Editor** (menu lateral) e execute:

```sql
CREATE TABLE contacts (
    id      BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name    TEXT NOT NULL,
    phone   TEXT NOT NULL
);
```

---

## 4. Inserir contatos de teste

Ainda no **SQL Editor**, insira os contatos:

```sql
INSERT INTO contacts (name, phone) VALUES
    ('Marcelo Baldi',  '5511999999999'),
    ('João Silva',     '5521988888888'),
    ('Ana Souza',      '5531977777777');
```

> **Dica**: substitua pelos números reais para os quais deseja enviar mensagens de teste. O formato do telefone deve ser `55 + DDD + número` (13 dígitos para celular).

---

## 5. Verificar os dados

Vá em **Table Editor** (menu lateral) → selecione a tabela `contacts`.
Você deve ver os 3 registros inseridos com `id`, `name` e `phone`.

---

## 6. Preencher o `.env`

Copie o `.env.example` para `.env` e preencha:

```env
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=eyJhbGciOi...
SUPABASE_TABLE=contacts
```

Pronto! O banco está configurado.
