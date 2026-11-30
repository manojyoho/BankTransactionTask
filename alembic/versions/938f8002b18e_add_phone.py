"""add phone

Revision ID: 938f8002b18e
Revises: ce9a3888f35d
Create Date: 2026-11-25 19:34:10.812703

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '938f8002b18e'
down_revision: Union[str, Sequence[str], None] = 'ce9a3888f35d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
