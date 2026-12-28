"""
Module: tasks.py
Description: Task definitions for the project (invoke based)
"""

from invoke import task, Context

from config.variables import CONTAINER_NAME

@task
def build(ctx: Context):
    """Build the Docker image for the project."""
    ctx.run(f"docker build -t {CONTAINER_NAME} .", pty=True)

@task
def up(ctx: Context):
    """Start the Docker container for the project."""
    ctx.run(f"docker compose down", pty=True)
    ctx.run(f"docker compose up -d", pty=True)