"""Add Fallback to profiles

Revision ID: f4b1a9c2d7e3
Revises: 221e34808e3c
Create Date: 2026-12-11 22:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "f4b1a9c2d7e3"
down_revision: Union[str, None] = "221e34808e3c"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # The batch copies the table. Other tables point at it, so the foreign
    # keys stay off while it does.
    op.execute("PRAGMA foreign_keys=OFF")
    # Off by default: every matching profile downloads its own video, as
    # before this setting existed.
    with op.batch_alter_table("trailerprofile", schema=None) as batch_op:
        batch_op.add_column(
            sa.Column(
                "fallback", sa.Boolean(), server_default="0", nullable=False
            )
        )
    op.execute("PRAGMA foreign_keys=ON")


def downgrade() -> None:
    op.execute("PRAGMA foreign_keys=OFF")
    with op.batch_alter_table("trailerprofile", schema=None) as batch_op:
        batch_op.drop_column("fallback")
    op.execute("PRAGMA foreign_keys=ON")
