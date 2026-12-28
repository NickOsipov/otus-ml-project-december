"""
Module: tasks.py
Description: Task definitions for the project (invoke based)
"""

from invoke import Context, task


@task
def up(ctx: Context):
    """Start the Docker container for the project."""
    ctx.run("docker compose down", pty=True)
    ctx.run("docker compose up -d", pty=True)

@task
def build(ctx: Context):
    """Build the Docker image for the project."""
    ctx.run("docker compose build", pty=True)

@task
def health(ctx: Context):
    """curl the health endpoint of the Docker container."""
    ctx.run("curl http://localhost:8000/ && echo", pty=True)
