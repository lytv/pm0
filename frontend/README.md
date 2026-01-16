# PM Agent Frontend

This frontend is based on [Vercel AI Chatbot](https://github.com/vercel/ai-chatbot) template, customized for Product Management workflows.

## Quick Start

1. Install dependencies:
   ```bash
   pnpm install
   ```

2. Set up environment:
   ```bash
   cp .env.local.example .env.local
   # Edit .env.local with your API keys
   ```

3. Run database migrations:
   ```bash
   pnpm db:push
   ```

4. Start development server:
   ```bash
   pnpm dev
   ```

5. Visit http://localhost:3001

## Key Features

- **Chat Interface**: Real-time streaming chat with file uploads
- **PM Workflows**: User story generation, RICE prioritization, PRD drafting
- **Authentication**: Better Auth with GitHub/Google OAuth
- **Responsive**: Mobile and desktop optimized

## Architecture

- Frontend calls `/api/chat` which proxies to FastAPI backend
- Backend handles LLM interactions, RAG retrieval, agent orchestration
- PostgreSQL stores conversations, users, and session data

## Customizations from Template

See `CUSTOMIZATION_PLAN.md` for details on what we kept, modified, and added.

## Development

- `pnpm dev` - Start dev server (port 3001)
- `pnpm build` - Build for production
- `pnpm lint` - Run ESLint
- `pnpm db:push` - Run database migrations
