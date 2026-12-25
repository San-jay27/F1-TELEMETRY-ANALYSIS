"""003_add_ml_prediction_intervals

Adds ml_prediction_intervals (80% prediction ranges for rows of ml_predictions).
Purely additive: no existing table is altered or dropped.

Revision ID: 003_ml_intervals
Revises: 002_ml_accuracy
Create Date: 2026-09-24 18:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

revision = '003_ml_intervals'
down_revision = '002_ml_accuracy'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'ml_prediction_intervals',
        sa.Column('id', sa.BigInteger(), primary_key=True, autoincrement=True),
        sa.Column('prediction_id', sa.BigInteger(), sa.ForeignKey('ml_predictions.id', ondelete='CASCADE'), nullable=False),
        sa.Column('pred_low', sa.Float(), nullable=False),
        sa.Column('pred_high', sa.Float(), nullable=False),
        sa.Column('confidence_level', sa.Float(), nullable=False, server_default='0.8'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()'), nullable=False),
    )
    op.create_index('idx_ml_prediction_intervals_prediction', 'ml_prediction_intervals', ['prediction_id'])


def downgrade():
    op.drop_index('idx_ml_prediction_intervals_prediction', table_name='ml_prediction_intervals')
    op.drop_table('ml_prediction_intervals')
