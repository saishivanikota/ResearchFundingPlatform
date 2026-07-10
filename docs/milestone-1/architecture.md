# System Architecture & Database Schema — Milestone 1

## 1. Scope note

The full product spec describes a microservices architecture (12+ services, Kafka/RabbitMQ,
Elasticsearch, FAISS, MongoDB, a dedicated AI/ML layer, etc). That is the target architecture
for the finished platform, not week 1-2. Milestone 1 is built as a **modular monolith**:
one FastAPI app with clearly separated modules (auth, profiles, datasets), one Postgres
database, and a React SPA. Modules are structured so they can be extracted into separate
services later without a rewrite — each has its own models/schemas/service/router files
and talks to the DB directly (no cross-module DB reach-through).

Deferred to later milestones (not built now): microservice split, message broker
(Kafka/RabbitMQ), Elasticsearch/FAISS vector search, MongoDB document store, ML
scoring/recommendation services, Kubernetes/CI-CD pipeline, notification system.

## 2. Milestone 1 Architecture

![Milestone 1 system architecture: React SPA calling the FastAPI modular monolith (Auth, Research Profile, and Publication & Patent Ingestion modules) over JWT-authenticated REST, backed by PostgreSQL, with the ingestion module calling out to the OpenAlex and PatentsView external APIs.](images/architecture-diagram.png)

<details>
<summary>Mermaid source</summary>

```mermaid
flowchart TB
    subgraph Client["Client"]
        Web["React SPA (Vite)"]
    end

    subgraph Backend["FastAPI Backend (modular monolith)"]
        Auth["Auth Module\n(JWT, RBAC)"]
        Profiles["Research Profile Module"]
        Datasets["Publication & Patent\nIngestion Module"]
    end

    subgraph DB["PostgreSQL"]
        Tables["users, research_profiles,\npublications, patents,\nassociation tables"]
    end

    subgraph External["External Data Sources"]
        OpenAlex["OpenAlex API\n(publications)"]
        PatentsView["PatentsView API\n(patents)"]
    end

    Web -- "JWT bearer / REST (JSON)" --> Auth
    Web -- "JWT bearer / REST (JSON)" --> Profiles
    Web -- "JWT bearer / REST (JSON)" --> Datasets

    Auth --> Tables
    Profiles --> Tables
    Datasets --> Tables

    Datasets -- "HTTPS" --> OpenAlex
    Datasets -- "HTTPS (API key)" --> PatentsView
```

Source: [images/architecture-diagram.mmd](images/architecture-diagram.mmd)
</details>

## 3. Entity-Relationship Diagram

![Entity-relationship diagram: USERS has one RESEARCH_PROFILES, which many-to-many links to PUBLICATIONS via PROFILE_PUBLICATIONS and to PATENTS via PROFILE_PATENTS.](images/er-diagram.png)

<details>
<summary>Mermaid source</summary>

```mermaid
erDiagram
    USERS ||--o| RESEARCH_PROFILES : "has"
    RESEARCH_PROFILES ||--o{ PROFILE_PUBLICATIONS : "links"
    PUBLICATIONS ||--o{ PROFILE_PUBLICATIONS : "linked by"
    RESEARCH_PROFILES ||--o{ PROFILE_PATENTS : "links"
    PATENTS ||--o{ PROFILE_PATENTS : "linked by"

    USERS {
        int id PK
        string full_name
        string email UK
        string password_hash
        enum role
        bool is_active
        datetime created_at
        datetime updated_at
    }

    RESEARCH_PROFILES {
        int id PK
        int user_id FK
        string organization_name
        string organization_type
        text bio
        string[] research_domains
        string[] keywords
        string[] technology_areas
        datetime created_at
        datetime updated_at
    }

    PUBLICATIONS {
        int id PK
        string title
        string[] authors
        text abstract
        date publication_date
        string venue
        string doi
        string source
        string external_id UK
        int citation_count
        string url
        datetime created_at
    }

    PATENTS {
        int id PK
        string title
        string assignee
        string[] inventors
        date filing_date
        date publication_date
        string patent_number UK
        string classification
        string technology_domain
        int citation_count
        string source
        string url
        datetime created_at
    }

    PROFILE_PUBLICATIONS {
        int profile_id FK
        int publication_id FK
    }

    PROFILE_PATENTS {
        int profile_id FK
        int patent_id FK
    }
```

Source: [images/er-diagram.mmd](images/er-diagram.mmd)
</details>

### Design notes

- `research_domains` / `keywords` / `technology_areas` are stored as Postgres `ARRAY(String)`
  columns on `research_profiles` rather than fully normalized lookup tables. This is the
  simplest MVP shape and is queryable directly (`ANY()`/`@>` operators); if later milestones
  need tag-level analytics (e.g. "top 10 keywords across all profiles"), these can be
  migrated to normalized `domains`/`keywords` tables with a join table without touching the
  rest of the schema.
- `publications` and `patents` are a shared catalog, not owned by a single profile — the
  same publication/patent can be linked to multiple profiles (co-authors, shared assignee),
  and the catalog itself is the corpus later milestones will run trend/patent-landscape
  analysis over. `profile_publications` / `profile_patents` are the many-to-many link tables.
- `external_id` (publications) / `patent_number` (patents) are unique so repeated ingestion
  calls upsert instead of duplicating rows.
- Auth uses JWT bearer tokens (not sessions) so the API stays stateless — a requirement for
  eventually splitting modules into independently scalable services.

## 4. Migrations

Schema is managed with Alembic (`backend/alembic/`) rather than the ad-hoc
`create_tables.py` script, so schema changes across milestones are versioned and
reversible: `alembic revision --autogenerate -m "..."` / `alembic upgrade head`.
