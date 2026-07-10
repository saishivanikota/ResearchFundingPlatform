"""seed demo accounts for each role

Revision ID: 7783e1dbb741
Revises: 12a7765ef1b2
Create Date: 2026-07-10 00:44:34.242383

"""
from datetime import datetime
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

from app.core.security import hash_password

# revision identifiers, used by Alembic.
revision: str = '7783e1dbb741'
down_revision: Union[str, None] = '12a7765ef1b2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

SEED_USERS = [
    {
        "full_name": "Riya Researcher",
        "email": "researcher@example.com",
        "password": "Researcher123!",
        "role": "RESEARCHER",
        "profile": {
            "organization_name": "MIT",
            "organization_type": "university",
            "bio": "Working on deep learning methods for genomics.",
            "research_domains": ["Machine Learning", "Genomics"],
            "keywords": ["deep learning", "bioinformatics"],
            "technology_areas": ["AI/ML"],
        },
    },
    {
        "full_name": "Femi Founder",
        "email": "founder@example.com",
        "password": "Founder123!",
        "role": "STARTUP_FOUNDER",
        "profile": {
            "organization_name": "NeuroSpark Inc.",
            "organization_type": "startup",
            "bio": "Building diagnostic devices powered by edge AI.",
            "research_domains": ["Medical Devices", "Edge AI"],
            "keywords": ["diagnostics", "embedded ML"],
            "technology_areas": ["IoT", "AI/ML"],
        },
    },
    {
        "full_name": "Imani Manager",
        "email": "manager@example.com",
        "password": "Manager123!",
        "role": "INNOVATION_MANAGER",
        "profile": None,
    },
    {
        "full_name": "Alex Admin",
        "email": "admin@example.com",
        "password": "Admin123!",
        "role": "ADMINISTRATOR",
        "profile": None,
    },
]

SEED_EMAILS = [entry["email"] for entry in SEED_USERS]


def upgrade() -> None:
    bind = op.get_bind()

    users = sa.table(
        "users",
        sa.column("id", sa.Integer),
        sa.column("full_name", sa.String),
        sa.column("email", sa.String),
        sa.column("password", sa.String),
        sa.column("role", sa.String),
        sa.column("is_active", sa.Boolean),
        sa.column("created_at", sa.DateTime),
        sa.column("updated_at", sa.DateTime),
    )
    profiles = sa.table(
        "research_profiles",
        sa.column("id", sa.Integer),
        sa.column("user_id", sa.Integer),
        sa.column("organization_name", sa.String),
        sa.column("organization_type", sa.String),
        sa.column("bio", sa.Text),
        sa.column("research_domains", sa.ARRAY(sa.String)),
        sa.column("keywords", sa.ARRAY(sa.String)),
        sa.column("technology_areas", sa.ARRAY(sa.String)),
        sa.column("created_at", sa.DateTime),
        sa.column("updated_at", sa.DateTime),
    )

    now = datetime.utcnow()

    for entry in SEED_USERS:
        existing = bind.execute(
            sa.select(users.c.id).where(users.c.email == entry["email"])
        ).first()
        if existing:
            continue

        result = bind.execute(
            users.insert()
            .values(
                full_name=entry["full_name"],
                email=entry["email"],
                password=hash_password(entry["password"]),
                role=entry["role"],
                is_active=True,
                created_at=now,
                updated_at=now,
            )
            .returning(users.c.id)
        )
        user_id = result.scalar_one()

        if entry["profile"]:
            bind.execute(
                profiles.insert().values(
                    user_id=user_id,
                    created_at=now,
                    updated_at=now,
                    **entry["profile"],
                )
            )


def downgrade() -> None:
    bind = op.get_bind()
    users = sa.table("users", sa.column("id", sa.Integer), sa.column("email", sa.String))
    profiles = sa.table("research_profiles", sa.column("user_id", sa.Integer))

    seed_user_ids = bind.execute(
        sa.select(users.c.id).where(users.c.email.in_(SEED_EMAILS))
    ).scalars().all()

    if seed_user_ids:
        bind.execute(profiles.delete().where(profiles.c.user_id.in_(seed_user_ids)))
        bind.execute(users.delete().where(users.c.id.in_(seed_user_ids)))
