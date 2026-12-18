"""add phone number again

Revision ID: de0da37d7776
Revises: c5b260df00e1
Create Date: 2026-12-14 06:34:55.774076

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'de0da37d7776'
down_revision: Union[str, Sequence[str], None] = 'c5b260df00e1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('users',sa.Column('phone',sa.String(),nullable=True))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
