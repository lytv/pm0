# Implementation Plan Update - Vercel Template Fork

**Date:** January 16, 2026
**Updated By:** AI Assistant (based on user request)

## Summary

Updated implementation plan to use Vercel AI Chatbot template as foundation, significantly reducing development time and effort.

## Key Changes

### 1. Task 3 Complete Rewrite

**Before:** Build Next.js frontend from scratch
- Custom chat UI components
- Manual streaming implementation
- Custom auth setup
- ~3 weeks effort

**After:** Fork Vercel AI Chatbot template
- Production-ready chat UI (Message, Sidebar, MultimodalInput)
- AI SDK streaming already working
- Auth.js included (migrate to Better Auth)
- shadcn/ui components
- File upload handling
- ~1 week effort (customization only)

### 2. Timeline Reduction

| Phase | Original | Updated | Savings |
|-------|----------|---------|---------|
| Phase 1 (Infrastructure) | 2 weeks | 2 weeks | - |
| Phase 2 (Database & Auth) | 2 weeks | 2 weeks | - |
| Phase 3 (RAG & Agents) | 4 weeks | 4 weeks | - |
| **Phase 4 (UI)** | **3 weeks** | **1 week** | **-2 weeks** |
| Phase 5 (Integration) | 3 weeks | 3 weeks | - |
| Phase 6 (Deployment) | 2 weeks | 2 weeks | - |
| **TOTAL** | **16 weeks** | **14 weeks** | **-2 weeks** |

### 3. Cost Savings

**Labor cost savings:**
- 2 weeks × 4.5 FTE (avg) × $150/hour × 40 hours/week
- = **~$54,000 saved**

**Risk reduction:**
- Battle-tested code from Vercel
- Proven UI/UX patterns
- Fewer bugs expected in frontend

## What We Keep from Template

✅ **80% of template code:**
- `components/chat/*` - All chat components
- `components/ui/*` - shadcn/ui base components
- `app/(chat)/*` - Chat layouts
- `lib/ai/` - AI SDK utilities
- Streaming implementation
- File upload handling
- Tailwind + TypeScript setup

## What We Customize

🔧 **15% modifications:**
- `app/api/chat/route.ts` - Proxy to FastAPI instead of direct LLM
- `lib/db/schema.ts` - Align with PostgreSQL multi-schema
- `app/(auth)/*` - Migrate Auth.js → Better Auth
- Environment variables

## What We Add

➕ **5% new features:**
- PM task type selector (User Story / RICE / PRD)
- PM-specific artifacts (formatted outputs)
- Acontext integration
- RAG pipeline connection

## Implementation Strategy

### New Task 3 Steps:

1. **Clone template** - Fork `vercel/ai-chatbot` to `frontend/`
2. **Configure** - Update package.json, environment variables
3. **Test** - Verify chat UI works locally
4. **Document** - Create `CUSTOMIZATION_PLAN.md`
5. **Commit** - Save forked template to repo

### Subsequent Tasks:

- **Task 4:** Database schema alignment
- **Task 5:** Auth.js → Better Auth migration
- **Task 6:** `/api/chat` proxy to FastAPI
- **Task 7:** Add PM-specific UI components

## Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Template may have unexpected dependencies | Review package.json thoroughly, remove unused deps |
| Auth.js → Better Auth migration complex | Allocate 1 full week, test thoroughly |
| Template assumes Vercel platform | Configure for self-hosted (MinIO vs Vercel Blob) |
| Customization breaks template features | Keep customizations minimal, test after each change |

## Success Metrics

**Before (build from scratch):**
- 3 weeks frontend development
- Higher bug risk
- Custom code to maintain

**After (template fork):**
- 1 week customization
- Lower bug risk (proven code)
- Leverage Vercel updates
- 2 weeks saved = **Beta launch 2 weeks earlier**

## Approval

- [x] User confirmed: "A. Yes - Fork template"
- [x] Plan updated with new Task 3
- [x] Timeline adjusted (16w → 14w)
- [x] Execution notes updated

## Next Steps

1. Begin Task 1 (Docker infrastructure)
2. Progress through Tasks 1-2 as planned
3. Execute new Task 3 (fork template)
4. Continue with customization tasks

---

**File Updated:** `docs/plans/2026-01-16-pm-agent-full-mvp.md`
**Changelog Created:** `docs/plans/CHANGELOG-template-fork.md`
