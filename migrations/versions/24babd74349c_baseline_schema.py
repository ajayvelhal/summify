"""baseline schema

Revision ID: 24babd74349c
Revises: 63080a4a1071
Create Date: 2026-07-28 11:57:14.922263

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '24babd74349c'
down_revision: Union[str, Sequence[str], None] = '63080a4a1071'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
