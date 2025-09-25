from alembic import op
import sqlalchemy as sa


revision = '0001_create_tables'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'questions',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('text', sa.String(5000), nullable=False),
        sa.Column('created_at', sa.DateTime, server_default=sa.func.now(), nullable=False)
    )
    op.create_index('ix_questions_id', 'questions', ['id'])

    op.create_table(
        'answers',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('question_id', sa.Integer, sa.ForeignKey('questions.id'), nullable=False),
        sa.Column('text', sa.String(5000), nullable=False),
        sa.Column('user_id', sa.String(255), nullable=False),
        sa.Column('created_at', sa.DateTime, server_default=sa.func.now(), nullable=False),
    )
    op.create_index('ix_answers_id', 'answers', ['id'])
    op.create_index('ix_answers_question_id', 'answers', ['question_id'])
    op.create_index('ix_answers_user_id', 'answers', ['user_id'])


def downgrade():
    op.drop_index('ix_answers_user_id', 'answers')
    op.drop_index('ix_answers_question_id', 'answers')
    op.drop_index('ix_answers_id', 'answers')
    op.drop_table('answers')

    op.drop_index('ix_questions_id', 'questions')
    op.drop_table('questions')
