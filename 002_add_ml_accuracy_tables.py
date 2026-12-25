"""002_add_ml_accuracy_tables

Adds ml_evaluations + ml_predictions for the Model Accuracy feature.
Purely additive: no existing table is altered or dropped.

Revision ID: 002_ml_accuracy
Revises: 001_create_f1_schema
Create Date: 2026-09-24 12:00:00.000000
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = '002_ml_accuracy'
down_revision = '001_create_f1_schema'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'ml_evaluations',
        sa.Column('id', sa.BigInteger(), primary_key=True, autoincrement=True),
        sa.Column('session_uid', sa.String(length=80), nullable=False),
        sa.Column('year', sa.Integer(), nullable=True),
        sa.Column('event_name', sa.String(length=120), nullable=True),
        sa.Column('round', sa.Integer(), nullable=True),
        sa.Column('model_version', sa.String(length=80), nullable=False),
        sa.Column('method', sa.String(length=80), nullable=False),
        sa.Column('laps_evaluated', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('metrics', postgresql.JSONB(), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column('driver_metrics', postgresql.JSONB(), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('evaluated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    )
    op.create_index('idx_ml_evaluations_session', 'ml_evaluations', ['session_uid', 'evaluated_at'])

    op.create_table(
        'ml_predictions',
        sa.Column('id', sa.BigInteger(), primary_key=True, autoincrement=True),
        sa.Column('evaluation_id', sa.BigInteger(), sa.ForeignKey('ml_evaluations.id', ondelete='CASCADE'), nullable=True),
        sa.Column('session_uid', sa.String(length=80), nullable=False),
        sa.Column('driver_code', sa.String(length=5), nullable=False),
        sa.Column('lap_number', sa.Integer(), nullable=False),
        sa.Column('model_name', sa.String(length=60), nullable=False),
        sa.Column('model_version', sa.String(length=80), nullable=False),
        sa.Column('predicted_value', sa.Float(), nullable=False),
        sa.Column('actual_value', sa.Float(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    )
    op.create_index('idx_ml_predictions_evaluation', 'ml_predictions', ['evaluation_id'])
    op.create_index('idx_ml_predictions_session_model', 'ml_predictions', ['session_uid', 'model_name'])


def downgrade():
    # Only removes the two tables this migration added.
    op.drop_index('idx_ml_predictions_session_model', table_name='ml_predictions')
    op.drop_index('idx_ml_predictions_evaluation', table_name='ml_predictions')
    op.drop_table('ml_predictions')
    op.drop_index('idx_ml_evaluations_session', table_name='ml_evaluations')
    op.drop_table('ml_evaluations')
