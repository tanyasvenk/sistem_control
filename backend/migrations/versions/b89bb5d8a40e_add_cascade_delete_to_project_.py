"""Add cascade delete to project_assignments

Revision ID: b89bb5d8a40e
Revises: 2788e8b4110a
Create Date: 2025-10-10 22:13:51.199769

"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = 'b89bb5d8a40e'
down_revision: Union[str, Sequence[str], None] = '2788e8b4110a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.drop_constraint("project_assignments_user_id_fkey", "project_assignments", type_="foreignkey")
    op.drop_constraint("project_assignments_project_id_fkey", "project_assignments", type_="foreignkey")

    op.create_foreign_key(
        "project_assignments_user_id_fkey",
        "project_assignments",
        "users",
        ["user_id"],
        ["id"],
        ondelete="CASCADE"
    )
    op.create_foreign_key(
        "project_assignments_project_id_fkey",
        "project_assignments",
        "projects",
        ["project_id"],
        ["id"],
        ondelete="CASCADE"
    )


def downgrade():
    op.drop_constraint("project_assignments_user_id_fkey", "project_assignments", type_="foreignkey")
    op.drop_constraint("project_assignments_project_id_fkey", "project_assignments", type_="foreignkey")

    op.create_foreign_key(
        "project_assignments_user_id_fkey",
        "project_assignments",
        "users",
        ["user_id"],
        ["id"]
    )
    op.create_foreign_key(
        "project_assignments_project_id_fkey",
        "project_assignments",
        "projects",
        ["project_id"],
        ["id"]
    )
