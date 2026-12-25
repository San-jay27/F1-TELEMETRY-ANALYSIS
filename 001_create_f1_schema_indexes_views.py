"""001_create_f1_schema_indexes_views

Revision ID: 001_create_f1_schema
Revises: 
Create Date: 2026-07-28 23:20:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '001_create_f1_schema'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # 1. Create Sessions table
    op.create_table(
        'sessions',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('session_uid', sa.String(length=50), nullable=False),
        sa.Column('year', sa.Integer(), nullable=False),
        sa.Column('grand_prix', sa.String(length=100), nullable=False),
        sa.Column('circuit_name', sa.String(length=100), nullable=False),
        sa.Column('total_laps', sa.Integer(), nullable=False, server_default='53'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()')),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('session_uid')
    )
    op.create_index('idx_sessions_year', 'sessions', ['year'])
    op.create_index('idx_sessions_grand_prix', 'sessions', ['grand_prix'])

    # 2. Create Drivers table
    op.create_table(
        'drivers',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('driver_code', sa.String(length=5), nullable=False),
        sa.Column('permanent_number', sa.Integer(), nullable=False),
        sa.Column('full_name', sa.String(length=100), nullable=False),
        sa.Column('team_name', sa.String(length=100), nullable=False),
        sa.Column('team_color', sa.String(length=10), nullable=False, server_default='#27F4D2'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()')),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('driver_code'),
        sa.UniqueConstraint('permanent_number')
    )
    op.create_index('idx_drivers_team_name', 'drivers', ['team_name'])

    # 3. Create Laps table with Foreign Keys, Composite Index & CHECK constraints
    op.create_table(
        'laps',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('session_uid', sa.String(length=50), nullable=False),
        sa.Column('driver_code', sa.String(length=5), nullable=False),
        sa.Column('lap_number', sa.Integer(), nullable=False),
        sa.Column('lap_time', sa.Float(), nullable=True),
        sa.Column('sector_1', sa.Float(), nullable=True),
        sa.Column('sector_2', sa.Float(), nullable=True),
        sa.Column('sector_3', sa.Float(), nullable=True),
        sa.Column('compound', sa.String(length=20), nullable=False, server_default='MEDIUM'),
        sa.Column('tyre_life', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('is_pit_out', sa.Boolean(), nullable=False, server_default='false'),
        sa.Column('is_valid', sa.Boolean(), nullable=False, server_default='true'),
        sa.ForeignKeyConstraint(['session_uid'], ['sessions.session_uid'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['driver_code'], ['drivers.driver_code'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.CheckConstraint('lap_number > 0', name='chk_lap_num_positive'),
        sa.CheckConstraint('lap_time IS NULL OR lap_time >= 0', name='chk_lap_time_positive')
    )
    op.create_index('idx_laps_session_driver_lap', 'laps', ['session_uid', 'driver_code', 'lap_number'], unique=True)

    # 4. Create TelemetryRecords table with Composite Indexes & CHECK constraints
    op.create_table(
        'telemetry_records',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('driver_code', sa.String(length=5), nullable=False),
        sa.Column('session_uid', sa.String(length=50), nullable=False),
        sa.Column('lap_number', sa.Integer(), nullable=False),
        sa.Column('timestamp', sa.DateTime(timezone=True), server_default=sa.text('now()')),
        sa.Column('distance', sa.Float(), nullable=False),
        sa.Column('speed', sa.Float(), nullable=False),
        sa.Column('rpm', sa.Integer(), nullable=False),
        sa.Column('gear', sa.Integer(), nullable=False),
        sa.Column('throttle', sa.Float(), nullable=False),
        sa.Column('brake', sa.Float(), nullable=False),
        sa.Column('drs', sa.Integer(), nullable=False),
        sa.Column('x', sa.Float(), nullable=False),
        sa.Column('y', sa.Float(), nullable=False),
        sa.Column('z', sa.Float(), nullable=True),
        sa.ForeignKeyConstraint(['session_uid'], ['sessions.session_uid'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.CheckConstraint('speed >= 0 AND speed <= 400', name='chk_speed_range'),
        sa.CheckConstraint('rpm >= 0 AND rpm <= 20000', name='chk_rpm_range'),
        sa.CheckConstraint('gear >= 0 AND gear <= 8', name='chk_gear_range'),
        sa.CheckConstraint('throttle >= 0 AND throttle <= 100', name='chk_throttle_range'),
        sa.CheckConstraint('brake >= 0 AND brake <= 100', name='chk_brake_range')
    )
    op.create_index('idx_telemetry_driver_session_lap', 'telemetry_records', ['driver_code', 'session_uid', 'lap_number'])
    op.create_index('idx_telemetry_timestamp', 'telemetry_records', ['timestamp'])
    op.create_index('idx_telemetry_distance', 'telemetry_records', ['distance'])

    # 5. Create PitStops table
    op.create_table(
        'pit_stops',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('session_uid', sa.String(length=50), nullable=False),
        sa.Column('driver_code', sa.String(length=5), nullable=False),
        sa.Column('lap_number', sa.Integer(), nullable=False),
        sa.Column('stop_duration_sec', sa.Float(), nullable=False),
        sa.Column('in_lap_time', sa.Float(), nullable=True),
        sa.Column('out_lap_time', sa.Float(), nullable=True),
        sa.Column('tyre_from', sa.String(length=20), nullable=False),
        sa.Column('tyre_to', sa.String(length=20), nullable=False),
        sa.ForeignKeyConstraint(['session_uid'], ['sessions.session_uid'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['driver_code'], ['drivers.driver_code'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.CheckConstraint('stop_duration_sec > 0', name='chk_stop_duration_positive')
    )
    op.create_index('idx_pit_session_driver', 'pit_stops', ['session_uid', 'driver_code', 'lap_number'])

    # 6. Create WeatherRecords table
    op.create_table(
        'weather_records',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('session_uid', sa.String(length=50), nullable=False),
        sa.Column('timestamp', sa.DateTime(timezone=True), server_default=sa.text('now()')),
        sa.Column('air_temp', sa.Float(), nullable=False),
        sa.Column('track_temp', sa.Float(), nullable=False),
        sa.Column('humidity', sa.Float(), nullable=False),
        sa.Column('rainfall', sa.Boolean(), nullable=False, server_default='false'),
        sa.Column('wind_speed', sa.Float(), nullable=False),
        sa.Column('wind_direction', sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(['session_uid'], ['sessions.session_uid'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_weather_session_time', 'weather_records', ['session_uid', 'timestamp'])

    # 7. Create SQL Views
    op.execute("""
    CREATE OR REPLACE VIEW view_fastest_laps AS
    SELECT 
        l.session_uid,
        l.driver_code,
        l.lap_number,
        l.lap_time,
        l.sector_1,
        l.sector_2,
        l.sector_3,
        l.compound
    FROM laps l
    INNER JOIN (
        SELECT session_uid, driver_code, MIN(lap_time) as min_lap_time
        FROM laps
        WHERE is_valid = TRUE AND lap_time IS NOT NULL
        GROUP BY session_uid, driver_code
    ) fl ON l.session_uid = fl.session_uid AND l.driver_code = fl.driver_code AND l.lap_time = fl.min_lap_time;
    """)


def downgrade():
    op.execute("DROP VIEW IF EXISTS view_fastest_laps;")
    op.drop_table('weather_records')
    op.drop_table('pit_stops')
    op.drop_table('telemetry_records')
    op.drop_table('laps')
    op.drop_table('drivers')
    op.drop_table('sessions')
