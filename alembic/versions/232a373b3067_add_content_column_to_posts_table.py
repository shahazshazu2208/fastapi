"""add content column to posts table

Revision ID: 232a373b3067
Revises: d92c4c69bf91
Create Date: 2026-07-24 19:52:54.214194

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '232a373b3067'
down_revision: Union[str, Sequence[str], None] = 'd92c4c69bf91'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts','content')
    pass
