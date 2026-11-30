"""create customer order product tables

Revision ID: 7981518e25d7
Revises: 938f8002b18e
Create Date: 2026-11-30 16:58:40.482937

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7981518e25d7'
down_revision: Union[str, Sequence[str], None] = '938f8002b18e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
