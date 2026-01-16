import alembic
from logging.config import fileConfig
from sqlalchemy import pool
from alembic.runtime.migration import MigrationContext
from alembic.script import ScriptDirectory
from app.db.base import Base
from app.core.config import get_settings
from app.models.user import User, Account, Session
from app.models.conversation import Conversation, Message
from sqlalchemy import create_engine

# this is the Alembic Config object
config = alembic.config.Config("alembic.ini")

# interpret the config file for Python logging
fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
target_metadata = Base.metadata

# Get settings for database URL
settings = get_settings()
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)


def run_migrations_offline():
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context = MigrationContext.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode."""
    connectable = create_engine(settings.DATABASE_URL, poolclass=pool.NullPool)

    with connectable.connect() as connection:
        context = MigrationContext.configure(
            connection=connection,
            opts={
                "target_metadata": target_metadata,
                "compare_type": True,
                "compare_server_default": True,
            }
        )

        with context.begin_transaction():
            context.run_migrations()


if alembic.context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
