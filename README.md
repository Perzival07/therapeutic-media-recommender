# Therapeutic Media Recommender 🎵🧠

An AI-powered system that analyzes browsing history to recommend therapeutic music based on detected emotional states.

## 🎯 Project Overview

This proof-of-concept uses sentiment analysis and LLMs to:
- Analyze browsing history from Google Takeout
- Detect emotional patterns using hybrid NLP/LLM approach
- Recommend therapeutic music to improve mental wellbeing

## 🏗️ Architecture

- **Frontend**: Next.js + React + TypeScript
- **Backend**: FastAPI + Python
- **AI/ML**: Hugging Face Transformers + Anthropic Claude
- **Database**: PostgreSQL (future)

## 📁 Project Structure
```
therapeutic-media-recommender/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── core/           # Core config
│   │   ├── models/         # Data models
│   │   ├── services/       # Business logic
│   │   └── utils/          # Utilities
│   ├── tests/
│   └── requirements.txt
├── frontend/               # Next.js frontend
│   ├── src/
│   │   ├── app/           # Next.js 14 app directory
│   │   ├── components/    # React components
│   │   ├── lib/           # Utilities
│   │   └── types/         # TypeScript types
│   └── package.json
├── docs/                  # Documentation
└── README.md
```

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- Git

### Installation

**Backend Setup:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend Setup:**
```bash
cd frontend
npm install
npm run dev
```

## 📊 Current Status

- [x] Repository setup
- [ ] Backend API structure
- [ ] Sentiment analysis pipeline
- [ ] LLM integration
- [ ] Music recommendation engine
- [ ] Frontend UI
- [ ] Google Takeout parser

## 🛠️ Tech Stack

**Backend:**
- FastAPI
- Transformers (Hugging Face)
- Anthropic API
- BeautifulSoup4
- Pandas

**Frontend:**
- Next.js 14
- React 18
- TypeScript
- Tailwind CSS
- shadcn/ui

## 📝 License

MIT

## 🤝 Contributing

This is a proof-of-concept project. Contributions welcome!

---

**Note**: This system is for research and wellbeing support only, not a replacement for professional mental health care.
