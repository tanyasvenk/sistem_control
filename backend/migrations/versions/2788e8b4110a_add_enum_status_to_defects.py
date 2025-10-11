"""Add Enum status to defects

Revision ID: 2788e8b4110a
Revises: 8d414f8ae984
Create Date: 2025-10-10 16:51:33.876335

"""
from alembic import op
from sqlalchemy.dialects import postgresql
from typing import Sequence, Union



# revision identifiers, used by Alembic.
revision: str = '2788e8b4110a'
down_revision: Union[str, Sequence[str], None] = '8d414f8ae984'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


status_enum = postgresql.ENUM('new', 'working', 'checking', 'closed', name='statusenum')

def upgrade():
    # 1. Создаём тип Enum
    status_enum.create(op.get_bind(), checkfirst=True)

    # 2. Преобразуем колонку через USING
    op.execute("""
        ALTER TABLE defects
        ALTER COLUMN status
        TYPE statusenum
        USING 
            CASE 
                WHEN status IS NULL THEN 'new'::statusenum
                WHEN status = 'open' THEN 'new'::statusenum
                ELSE status::statusenum
            END
    """)

def downgrade():
    op.execute("""
        ALTER TABLE defects
        ALTER COLUMN status
        TYPE VARCHAR(20)
        USING status::text
    """)

    status_enum.drop(op.get_bind(), checkfirst=True)