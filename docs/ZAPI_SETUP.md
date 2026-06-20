# Configuração da Z-API

Guia passo a passo para configurar a Z-API para envio de mensagens via WhatsApp.

---

## 1. Criar conta

1. Acesse [z-api.io](https://z-api.io) e crie uma conta gratuita.
2. No plano gratuito você tem direito a **1 instância** com envio limitado.

---

## 2. Criar instância

1. No painel, clique em **"Criar Nova Instância"**.
2. Dê um nome (ex: `desafio-b2bflow`).
3. Após criar, anote:
   - **Instance ID** → será o `ZAPI_INSTANCE_ID` no `.env`
   - **Instance Token** → será o `ZAPI_TOKEN` no `.env`

---

## 3. Obter o Client Token

1. Vá em **Configurações da Conta** (seu perfil).
2. Na seção **"Segurança"**, copie o **Client Token**.
   - Esse token é da conta, não da instância.
   - Será o `ZAPI_CLIENT_TOKEN` no `.env`

---

## 4. Conectar o WhatsApp

1. Na instância criada, clique em **"Conectar"**.
2. Escaneie o **QR Code** com o WhatsApp do celular:
   - Abra o WhatsApp → Menu (⋮) → **Dispositivos conectados** → **Conectar dispositivo**.
3. Aguarde o status mudar para **"Conectado"**.

> **Importante**: mantenha o celular conectado à internet durante os testes.

---

## 5. Preencher o `.env`

```env
ZAPI_INSTANCE_ID=123456
ZAPI_TOKEN=seu-token-aqui
ZAPI_CLIENT_TOKEN=seu-client-token-aqui
```

---

## 6. Testar a conexão (opcional)

Você pode testar direto pelo painel da Z-API clicando em **"Enviar Mensagem de Teste"** antes de rodar o script.

Pronto! A Z-API está configurada para enviar mensagens.
