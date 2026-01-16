# PM Agent - Product Requirements Document

> **AI-Powered Product Management Assistant**  
> *With Self-Learning Capabilities & Modern Infrastructure*

| Field | Value |
|-------|-------|
| Version | 2.1 |
| Status | Draft - Under Review |
| Author | Truong |
| Date | January 16, 2026 |
| Classification | Internal |
| Previous Version | 2.0 (January 16, 2026) |

---

## 1. Executive Summary

PM Agent là một AI-powered assistant được thiết kế để hỗ trợ Product Managers trong việc tự động hóa các công việc routine như viết user stories, ưu tiên features, tạo PRD, và nghiên cứu thị trường.

### What's New in v2.0

Version 2.0 introduces three major platform integrations:

| Integration | Purpose | Key Benefits |
|-------------|---------|--------------|
| **Acontext** | Context Data Platform | Session tracking, task observation, self-learning |
| **Vercel AI Chatbot** | UI/UX Framework | Production-ready chat, streaming, artifacts |
| **Better Auth** | Authentication | Social login, 2FA, multi-tenant support |

### Key Value Propositions

- **Giảm 80% thời gian** viết user stories và documentation
- **Data-driven decisions** được support bởi PM frameworks (RICE, MoSCoW, Kano)
- **Self-learning agent** tự cải thiện từ successful runs
- **Production-ready UI** với streaming, multimodal input, artifacts
- **Enterprise-grade auth** với social login và optional 2FA
- **Full observability** với task tracking và success metrics

---

## 2. Problem Statement

### 2.1 Current Pain Points

| Pain Point | Impact |
|------------|--------|
| Documentation Overload | 40% thời gian PM dành cho viết docs thay vì strategic work |
| Inconsistent Quality | User stories và PRDs thiếu standardization, gây miscommunication |
| Decision Paralysis | Thiếu data-driven framework để prioritize hàng trăm feature requests |
| Knowledge Silos | PM mới mất 6+ tháng để onboard, kiến thức không được systematize |
| Context Switching | PM phải switch giữa 10+ tools, giảm productivity 30% |
| No Learning Loop | AI tools không học từ feedback, lặp lại mistakes |

### 2.2 Target Users

#### Primary Persona: Junior PM
- **Experience:** 0-2 năm
- **Pain:** Không biết best practices, output chưa đạt chuẩn
- **Need:** Guidance, templates, validation, learning path
- **Goal:** Tăng tốc growth, build confidence

#### Secondary Persona: Solo PM / Startup PM
- **Context:** One-person PM team, startup environment
- **Pain:** Quá tải công việc, không có team support
- **Need:** Automation, delegation, force multiplier
- **Goal:** Ship faster với limited resources

#### Tertiary Persona: Tech Lead làm PM
- **Context:** Technical background, mới chuyển sang PM role
- **Pain:** Strong execution nhưng thiếu PM methodology
- **Need:** PM frameworks, customer empathy tools
- **Goal:** Balance technical và business perspectives

---

## 3. Solution Overview

### 3.1 Product Vision

> *"Empower every Product Manager to do their best work by automating routine tasks, providing AI-assisted insights grounded in real-world best practices, and continuously learning from successful outcomes."*

### 3.2 Core Capabilities

#### 3.2.1 PM Workflow Automation

| Capability | Description | Priority |
|------------|-------------|----------|
| **User Story Generator** | Input feature idea → Output formatted user stories với acceptance criteria | P0 |
| **Feature Prioritizer** | Input backlog → Output prioritized list với RICE/MoSCoW scores và reasoning | P0 |
| **PRD Assistant** | Input rough requirements → Output structured PRD draft | P1 |
| **Competitive Research** | Input product domain → Output competitor analysis matrix | P1 |
| **Stakeholder Communicator** | Input technical details → Output executive-friendly summary | P2 |
| **Metrics Advisor** | Input product type → Output recommended KPIs và tracking plan | P2 |

#### 3.2.2 Acontext Platform Capabilities (NEW)

| Capability | Description | Priority |
|------------|-------------|----------|
| **Session Tracking** | Mọi conversation được lưu trữ và monitor automatically | P0 |
| **Task Observation** | Real-time tracking của agent progress và activities | P0 |
| **Success Metrics** | Automatic measurement của task completion rates | P0 |
| **Self-Learning** | Agent học từ successful runs và cải thiện over time | P1 |
| **Skill Search** | Tìm kiếm và reuse learned PM skills/SOPs | P1 |

#### 3.2.3 UI/UX Capabilities (NEW - Vercel AI Chatbot)

| Capability | Description | Priority |
|------------|-------------|----------|
| **Streaming Responses** | Real-time response streaming với typing indicators | P0 |
| **Multimodal Input** | Support text, file attachments, và image uploads | P0 |
| **Artifacts** | Interactive code/text editors trong chat | P1 |
| **Rich Messages** | Message display với reasoning, citations, formatting | P0 |
| **Chat History** | Sidebar navigation cho conversation history | P0 |
| **AI Suggestions** | Smart follow-up question suggestions | P2 |

#### 3.2.4 Authentication Capabilities (NEW - Better Auth)

| Capability | Description | Priority |
|------------|-------------|----------|
| **Email/Password Auth** | Standard authentication với session management | P0 |
| **Social Sign-on** | GitHub và Google OAuth integration | P0 |
| **Two-Factor Auth (2FA)** | Optional TOTP-based 2FA cho enhanced security | P1 |
| **Multi-Tenant Support** | Organization/workspace management built-in | P1 |
| **Session Management** | Secure session handling với refresh tokens | P0 |

### 3.3 Key Differentiators

- **Reasoning-First:** Không chỉ generate content mà còn explain WHY với PM frameworks
- **Knowledge-Grounded:** RAG từ curated PM knowledge base → trustworthy advice
- **Context-Aware:** Memory của project history → consistent recommendations
- **Self-Learning:** Agent tự improve từ successful outcomes (Acontext)
- **Observable:** Full visibility vào agent activities và success rates
- **Production-Ready UI:** Enterprise-grade chat experience (Vercel)
- **Modern Auth:** Social login + optional 2FA (Better Auth)

---

## 4. Technical Architecture

### 4.1 System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         PM AGENT SYSTEM v2.0                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    FRONTEND (Next.js 14)                         │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │              Vercel AI Chatbot Components                 │   │   │
│  │  │  Chat.tsx │ Message.tsx │ MultimodalInput │ Artifact     │   │   │
│  │  │  Sidebar │ Suggestions │ CodeBlock │ FileUpload          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │              Better Auth Integration                      │   │   │
│  │  │  /api/auth/* │ Session Management │ JWT Issuance         │   │   │
│  │  │  GitHub OAuth │ Google OAuth │ Email/Password            │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │              Next.js API Routes (Proxy Layer)             │   │   │
│  │  │  /api/chat → FastAPI │ Streaming SSE Support             │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │  shadcn/ui │ TailwindCSS │ AI SDK │ TypeScript                  │   │
│  └─────────────────────────────┬───────────────────────────────────┘   │
│                                │ JWT Bearer Token                       │
│  ┌─────────────────────────────▼───────────────────────────────────┐   │
│  │                    BACKEND (FastAPI)                             │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │              JWT Validation Middleware                    │   │   │
│  │  │  Extract user_id, org_id from token                      │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │  ┌──────────────────────────────────────────────────────────┐   │   │
│  │  │                   API Endpoints                           │   │   │
│  │  │  /api/chat/stream │ /api/stories │ /api/priority         │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                  │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │   │
│  │  │ StoryAgent  │  │PriorityAgent│  │  ResearchAgent          │  │   │
│  │  └──────┬──────┘  └──────┬──────┘  └───────────┬─────────────┘  │   │
│  │         │                │                      │                │   │
│  │         └────────────────┼──────────────────────┘                │   │
│  │                          ▼                                       │   │
│  │              ┌─────────────────────┐                             │   │
│  │              │  Acontext Adapter   │                             │   │
│  │              │  - Session tracking │                             │   │
│  │              │  - Task reporting   │                             │   │
│  │              └──────────┬──────────┘                             │   │
│  └─────────────────────────┼─────────────────────────────────────────┘  │
│                            │ REST API calls                             │
│  ┌─────────────────────────▼────────────────────────────────────────┐  │
│  │                    ACONTEXT PLATFORM                              │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐   │  │
│  │  │  Sessions   │  │   Tasks     │  │   Spaces/Skills         │   │  │
│  │  │ (Chat logs) │  │(Observation)│  │  (Self-learning)        │   │  │
│  │  └─────────────┘  └─────────────┘  └─────────────────────────┘   │  │
│  │  ┌───────────────────────────────────────────────────────────┐   │  │
│  │  │              Dashboard (Metrics & Analytics)              │   │  │
│  │  │              Port 3000 (separate UI)                      │   │  │
│  │  └───────────────────────────────────────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                    DATA LAYER                                     │  │
│  │  ┌──────────────────────────────────────────────────────────┐   │  │
│  │  │              PostgreSQL (Shared Database)                 │   │  │
│  │  │  - auth schema (Better Auth: users, sessions, accounts)  │   │  │
│  │  │  - app schema (conversations, workspaces)                │   │  │
│  │  │  - acontext schema (sessions, tasks, skills)             │   │  │
│  │  └──────────────────────────────────────────────────────────┘   │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐   │  │
│  │  │ Qdrant      │  │ Redis       │  │ MinIO (S3-compatible)   │   │  │
│  │  │ (Vectors)   │  │ (Cache)     │  │ (File storage)          │   │  │
│  │  └─────────────┘  └─────────────┘  └─────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                    EXTERNAL SERVICES                              │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐   │  │
│  │  │ Claude API  │  │ OpenAI API  │  │ Tool Integrations       │   │  │
│  │  │ (Primary)   │  │ (Embeddings)│  │ (Jira/Linear - Phase 2) │   │  │
│  │  └─────────────┘  └─────────────┘  └─────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘

Auth Flow:
1. User authenticates via Better Auth (in Next.js)
2. Better Auth issues JWT token
3. Frontend includes JWT in requests to FastAPI
4. FastAPI validates JWT and extracts user context
5. All subsequent operations use validated user_id and org_id
```

### 4.2 Technology Stack

#### 4.2.1 Frontend Stack (TypeScript)

| Component | Technology | Rationale |
|-----------|------------|-----------|
| Framework | Next.js 14 (App Router) | SSR, great DX, Vercel ecosystem |
| UI Components | Vercel AI Chatbot + shadcn/ui | Production-ready, accessible |
| Styling | TailwindCSS | Utility-first, consistent design |
| State Management | AI SDK hooks + Zustand | Streaming support, simple state |
| Auth Client | Better Auth React | Type-safe auth hooks |

#### 4.2.2 Backend Stack (Python)

| Component | Technology | Rationale |
|-----------|------------|-----------|
| Framework | FastAPI | Async support, type hints, OpenAPI, SSE streaming |
| Agent Framework | LangChain + CrewAI | Multi-agent support, 500+ integrations |
| Vector Database | Qdrant | Production-ready, filtering support, no migration needed |
| LLM Provider | Claude API (primary) | Superior reasoning, longer context, prompt caching |
| Embeddings | OpenAI text-embedding-3-small | Cost-effective ($0.02/1M tokens), 1536 dims |
| LLM Fallback | GPT-4o | Backup for availability |
| ORM | SQLAlchemy + Alembic | Python ecosystem, migrations, type safety |

#### 4.2.3 Platform Services

| Component | Technology | Rationale |
|-----------|------------|-----------|
| Context Platform | Acontext (self-hosted) | Session tracking, self-learning |
| Authentication | Better Auth | Modern auth, TypeScript-first |
| Database | PostgreSQL | Robust, scalable, ACID |
| Cache | Redis | Session cache, real-time |
| Message Queue | RabbitMQ | Task queue for agents |
| Object Storage | MinIO (S3-compatible) | Artifact storage |

### 4.3 RAG Knowledge Base

Knowledge sources (curated, not raw scraped):

- **PM Methodologies:** Agile, Scrum, Lean Startup, Jobs-to-be-Done, Design Thinking
- **Prioritization Frameworks:** RICE, MoSCoW, Kano Model, Value vs Effort Matrix
- **Case Studies:** Product Hunt success stories, company retrospectives (anonymized)
- **Templates:** User story formats, PRD templates, roadmap structures
- **Company Context:** Internal docs, past decisions, product history (per tenant)
- **Learned Skills:** SOPs từ successful agent runs (via Acontext)

### 4.4 Infrastructure Requirements (NEW)

#### 4.4.1 Docker Compose Stack

```yaml
# docker-compose.yml overview
services:
  # Core Application
  frontend:        # Next.js 14 app
  backend:         # FastAPI server
  
  # Acontext Platform
  acontext-api:    # Acontext REST API (port 8029)
  acontext-ui:     # Acontext Dashboard (port 3000)
  
  # Data Services
  postgres:        # PostgreSQL 15
  redis:           # Redis 7
  rabbitmq:        # RabbitMQ 3
  minio:           # MinIO (S3-compatible)
  
  # Vector Store
  qdrant:          # Qdrant vector database
```

#### 4.4.2 Resource Requirements

| Environment | CPU | RAM | Storage | Notes |
|-------------|-----|-----|---------|-------|
| Development | 4 cores | 8GB | 20GB | Local Docker |
| Staging | 4 cores | 16GB | 50GB | Single server |
| Production | 8+ cores | 32GB+ | 100GB+ | Kubernetes recommended |

#### 4.4.3 Port Mapping

| Service | Port | Purpose |
|---------|------|---------|
| Frontend | 3001 | Next.js application |
| Backend API | 8000 | FastAPI server |
| Acontext API | 8029 | Context platform API |
| Acontext UI | 3000 | Acontext dashboard |
| PostgreSQL | 5432 | Database |
| Redis | 6379 | Cache |
| RabbitMQ | 5672 | Message queue |
| RabbitMQ UI | 15672 | Management console |
| MinIO | 9000 | Object storage |
| MinIO Console | 9001 | Storage management |
| Qdrant | 6333 | Vector database |

### 4.5 RAG Pipeline Architecture

#### 4.5.1 Knowledge Base Structure

```
knowledge_base/
├── methodologies/
│   ├── agile_scrum.md
│   ├── lean_startup.md
│   ├── design_thinking.md
│   └── jobs_to_be_done.md
├── frameworks/
│   ├── rice_prioritization.md
│   ├── moscow_method.md
│   ├── kano_model.md
│   └── value_vs_effort.md
├── templates/
│   ├── user_story_template.md
│   ├── prd_template.md
│   ├── roadmap_template.md
│   └── feature_spec_template.md
├── case_studies/
│   ├── product_hunt_success.md
│   ├── b2b_saas_pivots.md
│   └── marketplace_growth.md
└── metadata/
    └── knowledge_index.json  # Curated metadata, tags, categories
```

#### 4.5.2 Ingestion Pipeline

**Flow:** `Document Sources → Validator → Chunker → Embedder → Qdrant`

**Step 1: Document Curation (Manual)**

```bash
# Curator workflow
./scripts/add_knowledge.sh methodologies/design_thinking.md

# Validation checks:
# - Valid Markdown format
# - Frontmatter present (title, category, tags, version)
# - Minimum quality (>500 words, proper structure)
# - No PII or sensitive data
# - Unique content (no duplicates)
```

**Document Frontmatter Example:**

```markdown
---
title: "RICE Prioritization Framework"
category: frameworks
tags: [prioritization, scoring, product-management]
version: 1.0
updated: 2026-01-15
source: internal
---

# RICE Prioritization Framework
...
```

**Step 2: Chunking Strategy**

| Strategy | Use Case | Configuration |
|----------|----------|---------------|
| Markdown-aware | Structured docs | Split by headers (##, ###) |
| Semantic | Narratives, case studies | RecursiveCharacterTextSplitter |
| Fixed | Templates | 500 chars, 50 char overlap |

```python
# backend/services/rag/ingestion.py
from langchain.text_splitter import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from langchain.schema import Document

def chunk_document(doc_path: str) -> list[Document]:
    """Chunk document with markdown-aware splitting."""
    with open(doc_path, encoding='utf-8') as f:
        content = f.read()

    # Split by headers first
    header_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "title"),
            ("##", "section"),
            ("###", "subsection")
        ]
    )
    chunks = header_splitter.split_text(content)

    # Further split large sections
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len
    )

    final_chunks = []
    for chunk in chunks:
        if len(chunk.page_content) > 500:
            final_chunks.extend(text_splitter.split_documents([chunk]))
        else:
            final_chunks.append(chunk)

    return final_chunks
```

**Step 3: Embedding Model**

| Option | Quality | Cost | Decision |
|--------|---------|------|----------|
| OpenAI text-embedding-3-small | High (1536 dims) | $0.02/1M tokens | ✅ **Selected** |
| sentence-transformers/all-MiniLM-L6-v2 | Medium (384 dims) | $0 (self-hosted) | Backup option |
| voyage-02 | Highest | $0.12/1M tokens | Overkill for MVP |

**Cost Projection:**
- 50 docs × 10 chunks/doc × 500 tokens/chunk = 250K tokens
- One-time cost: $0.02 × 0.25 = **$0.005**
- Monthly updates (~10 new docs): **< $1/month**

**Step 4: Vector Storage (Qdrant)**

```python
# backend/services/rag/vector_store.py
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
import openai

class VectorStore:
    def __init__(self):
        self.client = QdrantClient(host="qdrant", port=6333)
        self.collection_name = "pm_knowledge"
        self._init_collection()

    def _init_collection(self):
        """Initialize Qdrant collection with proper schema."""
        self.client.recreate_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=1536,  # OpenAI text-embedding-3-small
                distance=Distance.COSINE
            )
        )

    async def add_documents(self, docs: list[Document]):
        """Embed and store documents in Qdrant."""
        # Generate embeddings
        texts = [doc.page_content for doc in docs]
        response = await openai.embeddings.create(
            input=texts,
            model="text-embedding-3-small"
        )
        embeddings = [item.embedding for item in response.data]

        # Create points
        points = [
            PointStruct(
                id=i,
                vector=embeddings[i],
                payload={
                    "content": doc.page_content,
                    "category": doc.metadata.get("category", "general"),
                    "source": doc.metadata.get("source", "unknown"),
                    "title": doc.metadata.get("title", ""),
                    "tags": doc.metadata.get("tags", [])
                }
            )
            for i, doc in enumerate(docs)
        ]

        # Upsert to Qdrant
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )
```

#### 4.5.3 Retrieval Strategy

**Hybrid Approach: Vector Search + Metadata Filtering**

```python
# backend/services/rag/retrieval.py
from qdrant_client.models import Filter, FieldCondition, MatchValue

async def retrieve_context(
    query: str,
    task_type: str,
    limit: int = 5
) -> list[Document]:
    """Retrieve relevant context with task-aware filtering."""

    # 1. Generate query embedding
    response = await openai.embeddings.create(
        input=query,
        model="text-embedding-3-small"
    )
    query_embedding = response.data[0].embedding

    # 2. Determine relevant category based on task type
    category = get_category_for_task(task_type)

    # 3. Vector search with metadata filter
    results = qdrant_client.search(
        collection_name="pm_knowledge",
        query_vector=query_embedding,
        limit=limit * 2,  # Retrieve more for re-ranking
        query_filter=Filter(
            must=[
                FieldCondition(
                    key="category",
                    match=MatchValue(value=category)
                )
            ]
        )
    )

    # 4. Re-rank by relevance score (optional Phase 2: use cross-encoder)
    # For MVP: trust vector similarity
    top_results = results[:limit]

    # 5. Format as context
    return [
        {
            "content": r.payload["content"],
            "source": r.payload["title"],
            "score": r.score
        }
        for r in top_results
    ]

def get_category_for_task(task_type: str) -> str:
    """Map task types to knowledge categories."""
    mapping = {
        "user_story": "templates",
        "prioritization": "frameworks",
        "prd": "templates",
        "research": "case_studies",
        "general": "methodologies"
    }
    return mapping.get(task_type, "methodologies")
```

#### 4.5.4 Version Control & CI/CD

**Git-based Knowledge Management:**

```bash
# Repository structure
pm-agent-knowledge/
├── .git/
├── knowledge_base/       # All markdown docs
├── scripts/
│   ├── add_knowledge.sh
│   ├── validate.py
│   └── ingest_all.py
└── .github/workflows/
    └── ingest_on_push.yml
```

**Automated Ingestion on Changes:**

```yaml
# .github/workflows/ingest_on_push.yml
name: Ingest Knowledge Base
on:
  push:
    branches: [main]
    paths:
      - 'knowledge_base/**'

jobs:
  ingest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Run ingestion
        run: python scripts/ingest_all.py
        env:
          QDRANT_URL: ${{ secrets.QDRANT_URL }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}

      - name: Notify on failure
        if: failure()
        uses: 8398a7/action-slack@v3
        with:
          status: ${{ job.status }}
          text: 'Knowledge ingestion failed!'
```

**Approval Workflow:**

```
1. Curator proposes new doc → creates branch `knowledge/topic-name`
2. Adds document to knowledge_base/category/
3. Creates Pull Request to main
4. CI validates format + quality
5. Admin reviews content
6. Merge → Auto-triggers ingestion
7. New knowledge available in <5 minutes
```

#### 4.5.5 Monitoring & Metrics

**Track RAG performance:**

| Metric | Target | How to Measure |
|--------|--------|----------------|
| Retrieval Precision@5 | > 80% | Manual eval: Are top 5 results relevant? |
| Retrieval Latency (p95) | < 200ms | Prometheus metrics on retrieval endpoint |
| Knowledge Base Size | 50 docs (MVP) → 200 (Scale) | Count files in knowledge_base/ |
| Embedding Cost | < $10/month | Track OpenAI API usage |
| Cache Hit Rate | > 60% | Redis cache for repeated queries |

**Quality Assurance:**

```python
# scripts/eval_rag.py - Run weekly
test_queries = [
    ("How do I write a user story?", "templates"),
    ("What is RICE scoring?", "frameworks"),
    ("Product-market fit case studies", "case_studies")
]

for query, expected_category in test_queries:
    results = retrieve_context(query, task_type="general")
    actual_category = results[0]["category"]

    assert actual_category == expected_category, \
        f"Expected {expected_category}, got {actual_category}"

    print(f"✅ Query '{query}' retrieved correct category")
```

---

## 5. User Stories & Requirements

### 5.1 Epic: User Story Generation

#### US-001: Generate User Stories from Feature Idea

**As a** PM,  
**I want to** input a rough feature idea and receive well-formatted user stories,  
**So that** I can quickly document requirements without starting from scratch.

**Acceptance Criteria:**
- [ ] Input accepts natural language description (min 10 words)
- [ ] Output follows "As a [user], I want [goal], so that [benefit]" format
- [ ] Each story includes 3-5 acceptance criteria
- [ ] Response time < 10 seconds
- [ ] Stories are editable before export
- [ ] Session tracked in Acontext

#### US-002: Bulk Story Generation

**As a** PM planning a new epic,  
**I want to** generate multiple related user stories from a single feature description,  
**So that** I can efficiently populate my backlog.

**Acceptance Criteria:**
- [ ] System identifies sub-features and generates 3-10 stories per epic
- [ ] Stories are logically grouped and sequenced
- [ ] Dependency relationships are suggested
- [ ] Export to Jira/Linear với single click
- [ ] Agent learns from accepted stories (Acontext self-learning)

### 5.2 Epic: Feature Prioritization

#### US-003: RICE Score Calculation

**As a** PM with a large backlog,  
**I want** the agent to calculate RICE scores for my features based on provided inputs,  
**So that** I can make data-driven prioritization decisions.

**Acceptance Criteria:**
- [ ] System prompts for Reach, Impact, Confidence, Effort inputs
- [ ] Provides guidance on estimating each factor
- [ ] Calculates and ranks features by RICE score
- [ ] Explains reasoning for top 5 and bottom 5
- [ ] Allows manual override với audit trail
- [ ] Task progress observable in Acontext

#### US-004: Multi-Framework Comparison

**As a** PM presenting to stakeholders,  
**I want** to see prioritization results from multiple frameworks (RICE, MoSCoW, Value/Effort),  
**So that** I can justify decisions comprehensively.

**Acceptance Criteria:**
- [ ] Support RICE, MoSCoW, Kano, Value/Effort frameworks
- [ ] Side-by-side comparison view
- [ ] Export as presentation-ready format
- [ ] Success metrics tracked automatically

### 5.3 Epic: Acontext Integration (NEW)

#### US-005: Session Tracking

**As a** PM using PM Agent,  
**I want** all my conversations automatically saved and tracked,  
**So that** I can review history and the system can learn from interactions.

**Acceptance Criteria:**
- [ ] Every chat session automatically creates Acontext session
- [ ] Messages stored with timestamps and metadata
- [ ] Session searchable by content, date, topic
- [ ] Privacy controls for sensitive conversations
- [ ] Export conversation history

#### US-006: Task Observation

**As a** PM or Admin,  
**I want** to see real-time progress of agent tasks,  
**So that** I know what the agent is doing and can intervene if needed.

**Acceptance Criteria:**
- [ ] Dashboard shows active tasks
- [ ] Progress percentage và current step visible
- [ ] Ability to pause/cancel long-running tasks
- [ ] Task history với success/failure status
- [ ] Alerts for stuck or failed tasks

#### US-007: Self-Learning from Success

**As a** PM Agent system,  
**I want** to learn from successful task completions,  
**So that** I can improve recommendations over time.

**Acceptance Criteria:**
- [ ] Track which stories/PRDs were accepted by user
- [ ] Store successful patterns as "skills" in Acontext
- [ ] Search and retrieve relevant skills for new tasks
- [ ] Measure improvement in acceptance rates over time
- [ ] Admin can review và curate learned skills

#### US-008: Success Metrics Dashboard

**As a** PM or Admin,  
**I want** to see metrics on agent performance,  
**So that** I can understand ROI and identify improvement areas.

**Acceptance Criteria:**
- [ ] Task completion rate by type
- [ ] Average time per task
- [ ] User satisfaction scores
- [ ] Learning progress (skills acquired)
- [ ] Comparison over time periods

### 5.4 Epic: UI/UX Enhancement (NEW)

#### US-009: Streaming Chat Experience

**As a** PM using PM Agent,  
**I want** to see responses stream in real-time,  
**So that** I don't wait for complete responses and can start reading immediately.

**Acceptance Criteria:**
- [ ] Responses stream token by token
- [ ] Typing indicator while generating
- [ ] Ability to stop generation mid-stream
- [ ] Smooth scrolling as content appears
- [ ] Works on mobile và desktop

#### US-010: File and Image Attachments

**As a** PM,  
**I want** to attach files and images to my messages,  
**So that** I can provide context like mockups, spreadsheets, or documents.

**Acceptance Criteria:**
- [ ] Drag-and-drop file upload
- [ ] Support images (PNG, JPG, GIF)
- [ ] Support documents (PDF, DOCX, TXT)
- [ ] Support spreadsheets (XLSX, CSV)
- [ ] Preview attachments before sending
- [ ] Files stored in MinIO/S3

#### US-011: Interactive Artifacts

**As a** PM reviewing generated content,  
**I want** to edit PRDs, stories, and code directly in the chat,  
**So that** I can refine outputs without copy-pasting to external tools.

**Acceptance Criteria:**
- [ ] Inline text editor for PRDs
- [ ] Code editor với syntax highlighting
- [ ] Markdown preview
- [ ] Save edited versions
- [ ] Version comparison (diff view)

#### US-012: Chat History Navigation

**As a** PM with many conversations,  
**I want** a sidebar to navigate and search past chats,  
**So that** I can quickly find previous discussions.

**Acceptance Criteria:**
- [ ] Sidebar lists recent conversations
- [ ] Search by keyword, date, topic
- [ ] Pin important conversations
- [ ] Delete unwanted conversations
- [ ] Conversation titles auto-generated or editable

### 5.5 Epic: Authentication (NEW)

#### US-013: Social Sign-On

**As a** new user,  
**I want** to sign up using GitHub or Google,  
**So that** I don't need to create another password.

**Acceptance Criteria:**
- [ ] "Sign in with GitHub" button
- [ ] "Sign in with Google" button
- [ ] Account linking if email already exists
- [ ] Profile picture pulled from social account
- [ ] Clear consent for data access

#### US-014: Two-Factor Authentication

**As a** security-conscious user,  
**I want** to enable 2FA on my account,  
**So that** my account is protected even if password is compromised.

**Acceptance Criteria:**
- [ ] Optional 2FA enrollment in settings
- [ ] TOTP support (Google Authenticator, Authy)
- [ ] QR code for easy setup
- [ ] Backup codes for recovery
- [ ] Ability to disable 2FA

#### US-015: Organization/Workspace Management

**As a** team lead,  
**I want** to create workspaces and invite team members,  
**So that** we can collaborate on PM tasks.

**Acceptance Criteria:**
- [ ] Create new workspace
- [ ] Invite members via email
- [ ] Role management (Admin, Member, Viewer)
- [ ] Workspace-specific settings
- [ ] Data isolation between workspaces

---

## 6. MVP Scope & Phased Roadmap

### 6.1 Phase 1: MVP - Foundation

**Goal:** Core PM workflows + production-ready infrastructure + basic observability

| Feature | Scope | Priority | Effort |
|---------|-------|----------|--------|
| **Chat Interface** | Vercel AI Chatbot components, SSE streaming, typing indicators | P0 | 3 weeks |
| **User Story Generator** | Single feature → stories với acceptance criteria + reasoning | P0 | 2 weeks |
| **Feature Prioritizer** | RICE scoring ONLY với explanations | P0 | 1.5 weeks |
| **Authentication** | Better Auth với email/password ONLY (no OAuth yet) | P0 | 2 weeks |
| **Session Tracking** | Acontext records all conversations (read-only, searchable) | P0 | 3 weeks |
| **RAG Foundation** | Qdrant + 50 curated PM docs, category-filtered retrieval | P0 | 2.5 weeks |
| **Docker Infrastructure** | All services in docker-compose, health checks, monitoring | P0 | 2 weeks |

**Total Effort:** ~16 weeks with 2.5 FTE = **4 months**

**MVP Success Criteria:**
- ✅ 20 beta users onboarded
- ✅ 60% story acceptance rate (lowered from 70% - more realistic)
- ✅ NPS > 30
- ✅ Streaming first token < 500ms
- ✅ 99% session capture rate

**What's NOT in MVP:**
- ❌ Social OAuth (GitHub, Google) - Phase 2
- ❌ 2FA - Phase 2
- ❌ Task observation (real-time progress) - Phase 2
- ❌ Multi-framework prioritization - Phase 2
- ❌ File uploads - Phase 2
- ❌ Self-learning - Phase 3

### 6.2 Phase 2: Enhanced Experience

**Goal:** Improved UX + integrations + task observability

| Feature | Scope | Effort |
|---------|-------|--------|
| **Social OAuth** | GitHub và Google sign-in | 1 week |
| **2FA (Optional)** | TOTP-based two-factor auth | 1 week |
| **Multimodal Input** | Upload images, PDFs, spreadsheets (US-010) | 2 weeks |
| **Artifacts** | Interactive PRD/story editors (US-011) | 2 weeks |
| **Multi-Framework Prioritization** | MoSCoW, Kano, Value/Effort (US-004) | 1.5 weeks |
| **Task Observation** | Real-time agent progress tracking (US-006) | 2 weeks |
| **Jira/Linear Integration** | OAuth + two-way sync | 3 weeks |
| **PRD Assistant** | Generate structured PRD drafts | 2 weeks |

**Total Effort:** ~14.5 weeks = **3-4 months**

**Success Criteria:**
- 60% users adopt social OAuth
- 75% task completion rate (improved from MVP)
- File upload usage > 40% of sessions
- Jira/Linear integration adopted by > 30% users

### 6.3 Phase 3: Intelligence & Scale

**Goal:** Self-learning agents + enterprise features + specialization

| Feature | Scope | Effort |
|---------|-------|--------|
| **Self-Learning** | Agent learns patterns từ successful runs (US-007) | 4 weeks |
| **Skill Search & Reuse** | Find và apply learned SOPs from Acontext | 2 weeks |
| **Multi-Agent System** | Specialized sub-agents (StoryAgent, ResearchAgent) với CrewAI | 3 weeks |
| **Company-Specific RAG** | Upload internal docs, private knowledge base | 2 weeks |
| **Advanced Metrics** | Self-learning accuracy, skill reuse tracking (US-008) | 1 week |
| **Enterprise SSO** | SAML, OIDC support for enterprise customers | 2 weeks |
| **Model Fine-Tuning** | Fine-tune Claude/GPT on PM domain data | 4 weeks |
| **VS Code Extension** | IDE integration for PMs | 3 weeks |

**Total Effort:** ~21 weeks = **5-6 months**

**Success Criteria:**
- 70% self-learning accuracy
- 30% skill reuse rate
- Support 500+ users
- Enterprise customers (> 100 seats)
- Model fine-tuning improves acceptance rate to 85%+

---

## 7. Success Metrics

### 7.1 Quantitative Metrics

| Metric | Baseline | MVP Target | Scale Target |
|--------|----------|------------|--------------|
| User Story Creation Time | 30 min/story | 5 min/story | 2 min/story |
| PRD Draft Time | 4 hours | 45 min | 20 min |
| Story Acceptance Rate | N/A | > 60% | > 80% |
| Weekly Active Users | 0 | 50 | 500 |
| Tasks per Session | N/A | > 3 | > 7 |
| Response Latency (p95) | N/A | < 8s | < 5s |
| Streaming First Token | N/A | < 500ms | < 300ms |
| 7-day Retention | N/A | > 40% | > 60% |

### 7.2 Acontext-Specific Metrics (NEW)

**Phase 1 (MVP):**

| Metric | Description | Target |
|--------|-------------|--------|
| Session Capture Rate | % of conversations tracked automatically | > 99% |
| Session Search Accuracy | % of searches returning relevant past conversations | > 70% |
| Dashboard Engagement | % of beta users viewing Acontext UI weekly | > 30% |

**Phase 2:**

| Metric | Description | Target |
|--------|-------------|--------|
| Task Completion Rate | % of tasks finished successfully | > 75% |
| Task Observation Usage | % of long-running tasks user monitors in real-time | > 50% |
| Avg Task Duration | Average time for agent to complete tasks | < 30 seconds |

**Phase 3:**

| Metric | Description | Target |
|--------|-------------|--------|
| Self-Learning Accuracy | % of learned skills correctly applied to new tasks | > 70% |
| Skill Reuse Rate | % of tasks benefiting from learned skills vs generic | > 30% |
| Knowledge Growth | Number of validated skills learned per month | > 10 skills |

### 7.3 Authentication Metrics (NEW)

| Metric | Description | Target |
|--------|-------------|--------|
| Social Auth Adoption | % of users using GitHub/Google | > 60% |
| 2FA Enrollment | % of users enabling 2FA | > 20% |
| Auth Success Rate | Login attempts without errors | > 99% |
| Session Duration | Average session length | > 15 min |

### 7.4 Technical Metrics

| Metric | Target |
|--------|--------|
| RAG Retrieval Accuracy | > 80% relevant docs in top-5 |
| Error Rate | < 2% failed requests |
| Uptime | 99.5% availability |
| Cost per Query | < $0.05 average |
| Docker Stack Health | > 99% service uptime |

---

## 8. Risks & Mitigations

| Severity | Risk | Impact | Mitigation |
|----------|------|--------|------------|
| 🔴 High | LLM Hallucination | Incorrect PM advice | RAG grounding, confidence scores, human review |
| 🔴 High | Data Privacy | Sensitive product info exposed | Self-hosted Acontext, data isolation, encryption |
| 🔴 High | Infrastructure Complexity | Deployment failures | Docker Compose, health checks, runbooks |
| 🟡 Medium | Acontext Learning Curve | Slow adoption | Documentation, training, gradual rollout |
| 🟡 Medium | Better Auth Migration | Auth disruption | Parallel deployment, rollback plan |
| 🟡 Medium | API Cost Overrun | Unsustainable economics | Token optimization, caching, tiered pricing |
| 🟢 Low | Feature Creep | MVP delay | Strict scope governance, weekly reviews |
| 🟢 Low | Self-Learning Errors | Bad patterns learned | Admin review, skill curation, rollback |

---

## 9. Competitive Analysis

| Competitor | Strengths | Weaknesses | Our Advantage |
|------------|-----------|------------|---------------|
| Notion AI | Ecosystem, adoption | Generic, not PM-specific | PM frameworks + self-learning |
| Linear AI | Engineering focus | Limited PM features | Full PM workflow + observability |
| Productboard AI | PM focused | Expensive, complex | Simplicity + open source stack |
| ChatGPT/Claude | Capable, flexible | No PM context, no learning | Domain expertise + continuous improvement |

### Positioning Statement

> *"For Product Managers who need to move fast without sacrificing quality, PM Agent is the self-learning AI assistant that combines automation with PM expertise. Unlike generic AI tools, PM Agent provides recommendations grounded in proven frameworks, learns from your successes, and offers full visibility into its reasoning."*

---

## 10. Timeline & Resources

### 10.1 Resource Requirements

#### Recommended Team Composition

| Role | FTE | Responsibilities | Skills Required |
|------|-----|------------------|-----------------|
| Full-Stack Engineer | **1.5-2.0** | Backend (FastAPI, LangChain), Frontend (Next.js, React), API integration | Python, TypeScript, REST/SSE, Docker |
| ML/AI Engineer | **0.75** | RAG pipeline (Qdrant, embeddings), LangChain agents, Acontext integration | Python, LangChain, vector DBs, prompt engineering |
| DevOps Engineer | **0.5** | Docker Compose stack, CI/CD (GitHub Actions), monitoring (Prometheus/Grafana) | Docker, Linux, PostgreSQL, observability |
| Product Manager | **0.75-1.0** | User research, requirements, beta program, metrics analysis, roadmap | PM experience, data analysis, user interviewing |
| Designer | **0.25** | UI/UX design (Figma), user testing, Vercel components customization | UI/UX design, accessibility, prototyping |
| QA Engineer | **0.25** | Testing strategy, E2E tests (Playwright), user acceptance testing | Test automation, manual testing |
| **Total** | **4.0-4.75 FTE** | | |

**Why More Than Original 2.75 FTE:**
- Complex integrations (Acontext + Vercel + Better Auth) need dedicated focus
- RAG pipeline requires specialized ML knowledge
- Beta program management is time-intensive (PM)
- Quality assurance critical for LLM outputs (QA)

#### Alternative: Smaller Team (Higher Risk)

If constrained to **~3 FTE**, prioritize:
- 1.5 FTE Full-Stack (strong in both Python & TypeScript)
- 0.75 FTE ML/AI (doubles as DevOps for Docker)
- 0.75 FTE PM/Designer hybrid
- Outsource QA or use contract testers

**Trade-offs:**
- ⚠️ Slower development (MVP: 5-6 months instead of 4)
- ⚠️ Less polish, more technical debt
- ⚠️ PM stretched thin, risk of poor user research

### 10.2 Infrastructure Costs (Monthly)

#### MVP (50 users, ~500 queries/day)

| Item | Estimate | Notes |
|------|----------|-------|
| LLM API (Claude) | **$400-600** | Base: $900/month (500 queries × 3K tokens × $0.018 avg) **Optimized with prompt caching (90% discount on cached tokens) → $200-300** + embeddings $50 + contingency = **$400-600** |
| Hosting | **$150-200** | Hetzner dedicated (32GB RAM, 8 cores) €90/month OR DigitalOcean Droplet $160/month |
| PostgreSQL | **$0** | Docker self-hosted (sufficient for MVP) |
| Redis | **$0** | Docker self-hosted |
| MinIO | **$0** | Docker self-hosted |
| Qdrant | **$0** | Docker self-hosted |
| Monitoring | **$50** | Better Stack or Sentry paid tier (free tier exhausts quickly) |
| **Total** | **$600-850/month** | **Primary cost: LLM API (75%)** |

**Cost Optimization Strategies:**
- ✅ Claude prompt caching (90% discount on RAG context)
- ✅ Tiered models (Haiku for simple tasks, Sonnet for complex)
- ✅ Redis caching for repeated queries
- ✅ Response streaming với early stop

**Optimized MVP Cost: $400-500/month** (realistic target)

#### Scale (500 users, ~5K queries/day)

| Item | Estimate | Notes |
|------|----------|-------|
| LLM API (Claude/GPT) | **$2,000-3,000** | With caching + tiering optimizations |
| Hosting | **$800-1,000** | Kubernetes cluster (3 nodes) or managed container service |
| PostgreSQL | **$200** | AWS RDS db.t3.medium or equivalent |
| Redis | **$100** | ElastiCache t3.small or equivalent |
| S3/MinIO | **$150** | 100GB storage + requests (migrate to S3 for reliability) |
| Qdrant | **$0** | Still self-hosted (< 1M vectors, handles 500 users) |
| Monitoring | **$150** | Datadog/New Relic for APM + alerting |
| **Total** | **$3,400-4,600/month** | |

**Revenue Requirement (Breakeven):**
- MVP: $500/month ÷ 50 users = **$10/user/month minimum**
- Scale: $4,000/month ÷ 500 users = **$8/user/month minimum**

**Suggested Pricing:**
- Free tier: 10 queries/month
- Pro: $15/user/month (150 queries/month)
- Team: $12/user/month (500 queries/month, 5+ seats)
- Enterprise: Custom pricing

---

## 11. Appendix

### A. Glossary

| Term | Definition |
|------|------------|
| **RAG** | Retrieval-Augmented Generation - Technique combining search retrieval với LLM generation |
| **RICE Score** | Prioritization framework: (Reach × Impact × Confidence) / Effort |
| **MoSCoW** | Must have, Should have, Could have, Won't have |
| **LLM** | Large Language Model (GPT, Claude, Llama) |
| **CrewAI** | Framework for multi-agent AI systems |
| **Acontext** | Open-source Context Data Platform for AI agents |
| **Better Auth** | Modern TypeScript authentication framework |
| **TOTP** | Time-based One-Time Password (2FA method) |
| **SOP** | Standard Operating Procedure |
| **Artifact** | Interactive editable content block in chat |

### B. References

- [AI-research-SKILLs Repository](https://github.com/zechenzhangAGI/AI-research-SKILLs)
- [LangChain Documentation](https://langchain.com/docs)
- [CrewAI Documentation](https://crewai.com/docs)
- [Acontext Documentation](https://docs.acontext.com)
- [Better Auth Documentation](https://www.better-auth.com/docs)
- [Vercel AI Chatbot Template](https://github.com/vercel/ai-chatbot)
- "Inspired" by Marty Cagan - PM methodology reference

### C. Change Log

| Date | Version | Changes |
|------|---------|---------|
| Jan 15, 2026 | 1.0 | Initial PRD created |
| Jan 16, 2026 | 2.0 | Added Acontext, Vercel AI Chatbot, Better Auth integrations |
| Jan 16, 2026 | 2.1 | **Major architecture clarifications and optimizations:** <br>- Updated system architecture diagram với clear auth flow (Better Auth in Next.js, JWT to FastAPI)<br>- Changed vector DB from FAISS to Qdrant (production-ready from day 1)<br>- Added comprehensive RAG Pipeline Architecture (Section 4.5)<br>- Clarified phased roadmap: MVP focuses on foundation, Phase 2 adds UX enhancements, Phase 3 adds self-learning<br>- Updated Acontext metrics to align với phased approach<br>- Realistic infrastructure cost projections ($400-500/month MVP, $3.4-4.6K/month scale)<br>- Increased resource requirements to 4.0-4.75 FTE (more realistic)<br>- Added MinIO storage strategy với retention policies and backup<br>- Added pricing suggestions for revenue modeling |

### D. Infrastructure Setup Guide

#### D.1 Docker Compose Quick Start

```bash
# Clone repository
git clone https://github.com/your-org/pm-agent.git
cd pm-agent

# Configure environment
cp .env.example .env
# Edit .env with your API keys

# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f
```

#### D.2 Environment Variables

```bash
# LLM Providers
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...

# Database
DATABASE_URL=postgresql://user:pass@postgres:5432/pmagent

# Redis
REDIS_URL=redis://redis:6379

# MinIO/S3
MINIO_ENDPOINT=minio:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin

# Better Auth
BETTER_AUTH_SECRET=your-secret-key
GITHUB_CLIENT_ID=...
GITHUB_CLIENT_SECRET=...
GOOGLE_CLIENT_ID=...
GOOGLE_CLIENT_SECRET=...

# Acontext
ACONTEXT_API_URL=http://acontext-api:8029
```

#### D.3 MinIO/S3 Storage Strategy

**Bucket Structure:**

```
s3://pmagent/
├── temp/                    # Auto-delete after 7 days
│   └── {upload_id}/
├── uploads/                 # User-uploaded files (images, PDFs, spreadsheets)
│   └── {org_id}/
│       └── {user_id}/
│           └── {file_id}.{ext}
├── artifacts/               # Generated PRDs, stories (versioned)
│   └── {org_id}/
│       └── {conversation_id}/
│           ├── prd_v1.md
│           ├── prd_v2.md
│           └── stories.json
└── exports/                 # Conversation exports (auto-delete after 30 days)
    └── {org_id}/
        └── conversations_{timestamp}.zip
```

**Retention Policies (MinIO Lifecycle):**

```json
{
  "Rules": [
    {
      "ID": "delete-temp-uploads",
      "Status": "Enabled",
      "Filter": { "Prefix": "temp/" },
      "Expiration": { "Days": 7 }
    },
    {
      "ID": "delete-old-exports",
      "Status": "Enabled",
      "Filter": { "Prefix": "exports/" },
      "Expiration": { "Days": 30 }
    },
    {
      "ID": "archive-old-artifacts",
      "Status": "Enabled",
      "Filter": { "Prefix": "artifacts/" },
      "Expiration": { "Days": 365 }
    }
  ]
}
```

**Backup Strategy:**

```yaml
# docker-compose.yml - Add backup service
services:
  minio-backup:
    image: minio/mc:latest
    depends_on:
      - minio
    volumes:
      - ./backups:/backups
    entrypoint: >
      /bin/sh -c "
      mc alias set local http://minio:9000 ${MINIO_ACCESS_KEY} ${MINIO_SECRET_KEY};
      while true; do
        echo 'Starting daily backup...';
        mc mirror --remove local/pmagent /backups/$(date +%Y%m%d);
        find /backups -type d -mtime +30 -exec rm -rf {} +;
        echo 'Backup completed';
        sleep 86400;
      done
      "
```

**Cost Projection:**

| Item | MVP (50 users) | Scale (500 users) | Notes |
|------|----------------|-------------------|-------|
| Uploaded files (5MB/user/week) | 1GB/month | 10GB/month | Images, PDFs, spreadsheets |
| Artifacts (PRDs, stories) | 500MB/month | 5GB/month | Text files, compress well |
| Exports | 200MB/month | 2GB/month | JSON exports |
| **Total Storage** | ~2GB | ~20GB | |
| **Backup Storage** | 20GB local | 200GB local | 10x retention (30 days) |
| **MinIO (self-hosted)** | $0 | $0 | Included in server cost |
| **S3 (if migrate)** | $0.05/mo | $0.50/mo | $0.023/GB standard storage |

**Migration to S3 Trigger:**
- When reliability > cost (production, > 200 users)
- Need cross-region replication
- Want managed backup/disaster recovery

### E. Integration Checklists

#### E.1 Acontext Integration Checklist

- [ ] Install acontext-cli
- [ ] Configure Docker services
- [ ] Create AcontextAdapter service
- [ ] Integrate session tracking với chat endpoints
- [ ] Implement task observation for agents
- [ ] Setup self-learning pipeline
- [ ] Configure dashboard metrics
- [ ] Test E2E flows

#### E.2 Vercel AI Chatbot Migration Checklist

- [ ] Setup Next.js 14 project
- [ ] Install shadcn/ui components
- [ ] Create API bridge layer to FastAPI
- [ ] Implement streaming with AI SDK
- [ ] Migrate Chat component
- [ ] Add MultimodalInput component
- [ ] Implement Artifact component
- [ ] Setup Sidebar navigation
- [ ] Test responsive design

#### E.3 Better Auth Integration Checklist

- [ ] Install Better Auth dependencies
- [ ] Configure PostgreSQL adapter
- [ ] Setup email/password auth
- [ ] Configure GitHub OAuth
- [ ] Configure Google OAuth
- [ ] Implement 2FA plugin (optional)
- [ ] Setup organization plugin
- [ ] Create frontend auth hooks
- [ ] Migrate existing users
- [ ] Security audit

---

<div align="center">

**— End of Document —**

*PM Agent PRD v2.1 | January 16, 2026*
*Comprehensive technical review completed with architecture clarifications and cost optimizations*

</div>
