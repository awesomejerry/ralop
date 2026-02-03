# Setup Guide

## Prerequisites

- Node.js (v18 or higher)
- npm or yarn
- Git

## Installation

1. Clone the repository:
```bash
git clone https://github.com/awesomejerry/ralop.git
cd ralop
```

2. Install backend dependencies:
```bash
npm install
```

3. Install frontend dependencies:
```bash
cd frontend
npm install
cd ..
```

## Configuration

1. Copy the environment example file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your API keys:
   - Get an OpenAI API key from https://platform.openai.com/api-keys
   - Or get an Anthropic API key from https://console.anthropic.com/

## Running the Application

### Development Mode

**Backend:**
```bash
npm run dev
```
The backend will run on http://localhost:3000

**Frontend:**
In a new terminal:
```bash
npm run frontend:dev
```
The frontend will run on http://localhost:5173

### Production Mode

**Backend:**
```bash
npm start
```

**Frontend:**
```bash
npm run frontend:build
npm run frontend:preview
```

## Project Structure

```
ralop/
├── backend/           # Node.js backend server
│   └── src/
│       ├── routes/   # API route handlers
│       ├── controllers/ # Business logic
│       ├── services/  # LLM integrations
│       └── middleware/ # Auth, rate limiting, etc.
├── frontend/          # React frontend
│   └── src/
│       ├── components/ # React components
│       ├── pages/     # Page-level components
│       ├── services/  # API clients
│       └── styles/    # CSS stylesheets
├── docs/              # Documentation
├── prompts/           # LLM prompt templates
└── tests/             # Test files
```

## API Endpoints (Planned)

- `GET /health` - Health check
- `POST /api/dialogue/start` - Start a mediated dialogue
- `POST /api/dialogue/message` - Send a message in dialogue
- `GET /api/perspectives/:topic` - Get perspectives on a topic
- `POST /api/values/assess` - Take values assessment
- `GET /api/values/compare` - Compare values across users

## Troubleshooting

**Port already in use:**
Change the port in `.env` file:
```
PORT=3001
```

**CORS errors:**
The backend is configured to allow CORS. If you still see errors, check that the frontend URL is whitelisted in `backend/src/server.js`.

**LLM API errors:**
- Verify your API key is correct in `.env`
- Check that you have available credits/tokens
- Verify the API endpoint is accessible from your location

## Next Steps

1. Read the [README](../README.md) for project context
2. Check [DEVELOPMENT.md](./DEVELOPMENT.md) for contribution guidelines
3. Explore the [prompts/](../prompts/) directory for LLM prompt templates
