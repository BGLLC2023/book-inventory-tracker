"""update: feb 10 2026

Revision ID: 199386547fee
Revises: 3e7eb39debca
Create Date: 2026-02-10 16:16:14.953928

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '199386547fee'
down_revision: Union[str, Sequence[str], None] = '3e7eb39debca'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
