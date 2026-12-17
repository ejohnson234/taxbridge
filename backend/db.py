import os
from pathlib import Path

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB

root = Path(__file__).resolve().parents[1]
url = os.getenv("DATABASE_URL")
if url:
    url = url.replace("postgresql://", "postgresql+psycopg://", 1)
else:
    url = sa.URL.create(
        "postgresql+psycopg",
        username="taxbridge",
        database="postgres",
        port=5432,
        query={"host": str(root / ".pgdata")},
    )
engine = sa.create_engine(url, connect_args={"connect_timeout": 3}, pool_pre_ping=True)
metadata = sa.MetaData()


def table(name, *columns, **kw):
    return sa.Table(
        name,
        metadata,
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column(
            "created",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        *columns,
        **kw,
    )


def field(name, kind=sa.Text, **options):
    return sa.Column(name, kind, nullable=False, **options)


def link(name):
    return sa.Column(name, sa.ForeignKey(name + ".id"), nullable=False, index=True)


company = table("company", field("name", unique=True))
engagement = table(
    "engagement",
    link("company"),
    field("reference", unique=True),
    field("year", sa.Integer),
    field("facts"),
    sa.CheckConstraint("year=2025"),
)
batch = table(
    "batch",
    link("engagement"),
    field("filename"),
    field("digest"),
    field("original", sa.LargeBinary),
    sa.UniqueConstraint("engagement", "digest"),
)
ledger = table(
    "ledger",
    link("batch"),
    field("code"),
    field("debit", sa.Numeric(14, 2)),
    field("credit", sa.Numeric(14, 2)),
    field("detail", JSONB),
    sa.UniqueConstraint("batch", "code"),
    sa.CheckConstraint("debit>=0 and credit>=0 and debit*credit=0"),
)
run = table("run", link("batch"), field("event"), field("snapshot", JSONB))

allocation = table(
    "allocation",
    link("run"),
    field("code"),
    field("book", sa.Numeric(14, 2)),
    field("tax", sa.Numeric(14, 2)),
    field("delta", sa.Numeric(14, 2)),
    sa.UniqueConstraint("run", "code"),
    sa.CheckConstraint("book>=0 and tax>=0 and abs(delta)=abs(book-tax)"),
)
