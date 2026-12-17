from alembic import context

from backend.db import engine, metadata

with engine.begin() as connection:
    context.configure(
        connection=connection,
        target_metadata=metadata,
        include_object=lambda obj, name, *args: name != "taxbridge_demo",
    )
    with context.begin_transaction():
        context.run_migrations()
