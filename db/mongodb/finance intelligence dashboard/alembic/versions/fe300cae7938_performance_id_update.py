"""id name correction

Revision ID: fd4c2355586f
Revises: fe300cae7938
"""

from alembic import op
import sqlalchemy as sa


revision = "fd4c2355586f"
down_revision = "fe300cae7938"
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("performance_logs", recreate="always") as batch_op:

        batch_op.alter_column(
            "channel_id",
            existing_type=sa.Integer(),
            type_=sa.Integer(),
            nullable=False
        )

        batch_op.create_foreign_key(
            "fk_performance_logs_channel_id",
            "channel",
            ["channel_id"],
            ["id"]
        )


def downgrade():
    with op.batch_alter_table("performance_logs", recreate="always") as batch_op:

        batch_op.alter_column(
            "channel_id",
            existing_type=sa.Integer(),
            type_=sa.VARCHAR(),
            nullable=False
        )

        batch_op.create_foreign_key(
            "fk_performance_logs_channel_name",
            "channel",
            ["channel_id"],
            ["name"]
        )
