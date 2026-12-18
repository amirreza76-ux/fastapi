"""create phone number

Revision ID: c5b260df00e1
Revises: 
Create Date: 2026-12-14 05:35:36.592644

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c5b260df00e1'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('users',sa.Column('phone',sa.String(),nullable=True))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('users','phone')
    pass
