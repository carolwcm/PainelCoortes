# PainelCoortes

Painel de Coortes Hospitalares - Aplicação Web Full-Stack Monolítica.

## Tecnologias
- **Backend:** Python + FastAPI + Uvicorn
- **Frontend:** Vue 3 + TypeScript + Vite

## Estrutura do Projeto
- `src/`: Código backend do FastAPI.
- `src/static/dist/`: Localização dos arquivos compilados do frontend (servidos pelo FastAPI).
- `frontend/`: Código do frontend Vue.js.

## Como Executar
1. Instalar dependências python:
   ```bash
   pip install -r requirements.txt
   ```
2. Instalar dependências do frontend e fazer o build:
   ```bash
   cd frontend
   npm install
   npm run build
   ```
3. Executar o backend:
   ```bash
   python src/main.py
   ```
4. Acessar a aplicação em `http://localhost:8000`.
