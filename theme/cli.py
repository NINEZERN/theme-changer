#!/usr/bin/env python3
import json
import click
from pathlib import Path
from theme.modules import nvim, wallpapers


BASE_DIR = Path(__file__).parent.parent
THEMES_DIR = BASE_DIR / "theme/themes"


def get_themes():
    return [f.stem for f in THEMES_DIR.glob("*.json")]


def theme_name_complete(ctx, param, incomplete: str) -> list[str]:
    """
    Return matching theme names as plain strings.
    Click accepts strings for completion; avoid CompletionItem if your Click version lacks it.
    """
    choices = get_themes()
    return [c for c in choices if c.startswith(incomplete)]


@click.group()
def cli():
    """
    A simple command-line tool to manage and change the OS theme.
    """
    pass


@cli.command(name="list")
def list_cmd():
    """List available themes"""
    themes = get_themes()
    if not themes:
        click.echo("No themes found.")
        return
    click.echo("Available themes:")
    for t in themes:
        click.echo(f"  - {t}")


@click.argument(
    "name",
    shell_complete=theme_name_complete,
)
@cli.command()
def apply(name):
    """Apply a theme by name"""
    with open(THEMES_DIR / f"{name}.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    wallpapers.set(data["wallpaper"])
    nvim.set_theme(data["nvim_theme"])


if __name__ == "__main__":
    cli()
