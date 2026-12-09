"""init : users, activities, strava_tokens

Revision ID: 0001
Revises:
Create Date: 2026-12-09
"""

import sqlalchemy as sa

from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    sex = sa.Enum("M", "F", name="sex")
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("email", sa.String(255), nullable=False),
        sa.Column("password_hash", sa.String(255), nullable=False),
        sa.Column("first_name", sa.String(100), nullable=False),
        sa.Column("hr_rest", sa.Integer(), nullable=False, server_default="55"),
        sa.Column("hr_max", sa.Integer(), nullable=False, server_default="190"),
        sa.Column("sex", sex, nullable=False, server_default="M"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_users_email", "users", ["email"], unique=True)

    op.create_table(
        "activities",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("strava_id", sa.BigInteger(), unique=True),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("sport_type", sa.String(50), nullable=False),
        sa.Column("start_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("moving_time_s", sa.Integer(), nullable=False),
        sa.Column("distance_m", sa.Float(), nullable=False, server_default="0"),
        sa.Column("total_elevation_gain_m", sa.Float(), nullable=False, server_default="0"),
        sa.Column("average_heartrate", sa.Float()),
        sa.Column("load", sa.Float(), nullable=False, server_default="0"),
    )
    op.create_index("ix_activities_user_id", "activities", ["user_id"])
    op.create_index("ix_activities_start_date", "activities", ["start_date"])

    op.create_table(
        "strava_tokens",
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("athlete_id", sa.BigInteger(), nullable=False, unique=True),
        sa.Column("access_token", sa.String(255), nullable=False),
        sa.Column("refresh_token", sa.String(255), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("scope", sa.String(255), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("strava_tokens")
    op.drop_table("activities")
    op.drop_table("users")
    sa.Enum(name="sex").drop(op.get_bind(), checkfirst=True)
