# 🤖 KajarnakAI — Plateforme de Chatbots Intelligents

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-0.104-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Next.js-14-000000?style=for-the-badge&logo=next.js&logoColor=white" />
  <img src="https://img.shields.io/badge/PostgreSQL-15-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" />
</p>

## 🎯 Aperçu

**KajarnakAI** est une plateforme complète de création et déploiement de chatbots intelligents pour les entreprises. Elle permet de créer des assistants IA personnalisés capables de répondre aux clients 24h/24, de qualifier des leads et d'automatiser le support client.

## ✨ Fonctionnalités

- 🧠 **Moteur IA multi-modèles** — Support OpenAI GPT-4, Claude, Mistral et modèles locaux
- 💬 **Interface de chat en temps réel** — WebSocket avec typage en direct et indicateurs de présence
- 🎨 **Builder visuel de conversations** — Glisser-déposer pour créer des flux de conversation
- 📊 **Dashboard analytique** — Métriques de performance, satisfaction client, taux de résolution
- 🔗 **Intégrations** — WhatsApp, Telegram, Slack, Instagram, site web
- 🛡️ **Sécurité** — Chiffrement AES-256, RGPD compliant, authentification OAuth2
- 🌍 **Multilingue** — Français, Anglais, Espagnol, Portugais, Arabe
- 📱 **API REST complète** — Documentation Swagger/OpenAPI intégrée

## 🏗️ Architecture

```
KajarnakAI/
├── backend/
│   ├── app/
│   │   ├── api/           # Routes API REST
│   │   ├── core/          # Configuration & sécurité
│   │   ├── models/        # Modèles SQLAlchemy
│   │   ├── schemas/       # Schémas Pydantic
│   │   ├── services/      # Logique métier
│   │   └── ai/            # Moteur IA & RAG
│   ├── alembic/           # Migrations BDD
│   └── tests/             # Tests unitaires & intégration
├── frontend/
│   ├── src/
│   │   ├── app/           # Pages Next.js 14
│   │   ├── components/    # Composants React
│   │   ├── hooks/         # Hooks personnalisés
│   │   └── lib/           # Utilitaires & API client
│   └── public/
├── docker/
│   ├── docker-compose.yml
│   └── Dockerfile
└── docs/
```

## 🚀 Installation rapide

```bash
# Cloner le dépôt
git clone https://github.com/KajarnakLOKOSSOU2008/KajarnakAI.git
cd KajarnakAI

# Lancer avec Docker
docker-compose up -d

# Ou installation manuelle
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

cd ../frontend
npm install
npm run dev
```

## 📸 Captures d'écran

| Dashboard | Chat Interface | Builder |
|-----------|---------------|---------|
| Analytics en temps réel | Conversation fluide | Création visuelle |

## 🛠️ Stack technique

| Couche | Technologie |
|--------|------------|
| Frontend | Next.js 14, React 18, Tailwind CSS, shadcn/ui |
| Backend | FastAPI, Python 3.11, SQLAlchemy 2.0 |
| IA/ML | LangChain, OpenAI API, FAISS, RAG |
| Base de données | PostgreSQL 15, Redis 7 |
| Temps réel | WebSocket, Socket.IO |
| Déploiement | Docker, Nginx, GitHub Actions |

## 📄 Licence

MIT License — © 2026 Kajarnak Tech
