# 🍳 SmartRecipes AI

---

## 📌 Visão Geral

**SmartRecipes AI** é uma aplicação web que gera receitas culinárias a partir de ingredientes informados pelo usuário.

O projeto utiliza uma arquitetura moderna com **Frontend em React (Vite)** e **Backend em FastAPI**, já preparado para integração com **Inteligência Artificial (OpenAI)**. Caso a IA não esteja disponível (por exemplo, falta de créditos), o sistema utiliza automaticamente um **gerador de receitas simulado**, garantindo que a aplicação continue funcionando normalmente.

---

## 🚀 Funcionalidades

- 🥕 Inserção de ingredientes pelo usuário
- 🤖 Geração automática de receitas
- 🔌 Integração preparada para OpenAI
- 🛡️ Fallback automático quando a IA está indisponível
- 🧩 Arquitetura organizada por camadas
- 💻 Interface moderna e responsiva

---

## 🧱 Arquitetura do Projeto

```text
smartrecipes-ai/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── routes/
│   │   ├── services/
│   │   └── schemas/
│   └── requirements.txt
│
└── frontend/
    ├── src/
    ├── index.html
    ├── package.json
    └── vite.config.js
```

---

## 🛠️ Tecnologias Utilizadas

### 🔙 Backend

- Python 3.10+
- FastAPI
- Uvicorn
- Requests
- OpenAI SDK (opcional)

### 🔜 Frontend

- React
- Vite
- Axios
- JavaScript

---

## ▶️ Como Rodar o Projeto Localmente

### 1️⃣ Pré-requisitos

Antes de começar, certifique-se de ter instalado:

- ✅ **Python 3.10 ou superior**
- ✅ **Node.js 18+ (npm incluso)**
- ✅ **Git** (opcional, mas recomendado)

---

### 2️⃣ Clonar o Repositório

```bash
git clone https://github.com/seu-usuario/smartrecipes-ai.git
cd smartrecipes-ai
```

---

### 3️⃣ Executar o Backend (FastAPI)

Entre na pasta do backend:

```bash
cd backend
```

Crie e ative um ambiente virtual:

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / Mac
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Inicie o servidor:

```bash
uvicorn app.main:app --reload
```

O backend ficará disponível em:

```text
http://127.0.0.1:8000
```

Documentação automática da API (Swagger):

```text
http://127.0.0.1:8000/docs
```

---

### 4️⃣ Executar o Frontend (React + Vite)

Em outro terminal, entre na pasta do frontend:

```bash
cd frontend
```

Instale as dependências:

```bash
npm install
```

Inicie o projeto:

```bash
npm run dev
```

O frontend ficará disponível em:

```text
http://localhost:5173
```

---

## 🤖 Inteligência Artificial

- O sistema tenta gerar receitas utilizando **OpenAI** automaticamente
- Caso não haja créditos ou a API esteja indisponível:
  - Um **fallback (receita simulada)** é retornado
  - A aplicação continua funcionando normalmente

➡️ Quando créditos forem adicionados à OpenAI, **nenhuma alteração de código é necessária**.

---

## ⚠️ Observações Importantes

- O projeto foi desenvolvido com foco em **resiliência e boas práticas**
- Ideal para **estudos, portfólio e aprendizado prático**
- Estrutura pronta para evoluir com:
  - Banco de dados
  - Autenticação
  - Deploy em produção

---

## 📄 Licença

Este projeto é de uso livre para fins educacionais e de aprendizado.

---

✨ *Projeto desenvolvido com foco em arquitetura moderna, aprendizado contínuo e boas práticas de desenvolvimento.*

