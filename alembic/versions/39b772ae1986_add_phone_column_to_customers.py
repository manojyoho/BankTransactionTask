"""add phone column to customers

Revision ID: 39b772ae1986
Revises: 7981518e25d7
Create Date: 2026-11-30 17:03:05.394529

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '39b772ae1986'
down_revision: Union[str, Sequence[str], None] = '7981518e25d7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
