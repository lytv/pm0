# PM Agent Customization Plan

## Keep from Template (80%)
- ✅ `components/chat/*` - All chat UI components
- ✅ `components/ui/*` - shadcn/ui base components
- ✅ `app/(chat)/*` - Chat interface layouts
- ✅ `lib/ai/` - AI SDK streaming utilities
- ✅ Tailwind configuration
- ✅ TypeScript setup

## Modify (15%)
- 🔧 `app/api/chat/route.ts` - Proxy to FastAPI instead of direct LLM calls
- 🔧 `lib/db/schema.ts` - Align with our PostgreSQL multi-schema design
- 🔧 `app/(auth)/*` - Migrate from Auth.js to Better Auth (Task 5)
- 🔧 Environment variables

## Add New (5%)
- ➕ Task type selector (User Story / RICE / PRD)
- ➕ PM-specific artifacts (formatted outputs)
- ➕ Integration with Acontext
- ➕ Connection to RAG pipeline

## Remove
- ❌ Vercel Blob integration (use MinIO)
- ❌ Some unused providers (keep Anthropic, OpenAI)
