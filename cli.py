#!/usr/bin/env python3
import json
import click
from pathlib import Path
from modules import wallpapers, nvim

THEMES_DIR = Path("themes")


def get_themes():
    return [f.stem for f in THEMES_DIR.glob("*.json")]


@click.group()
def cli():
    """Theme Changer CLI"""
    pass


@cli.command()
def list():
    """List available themes"""
    themes = get_themes()
    if not themes:
        click.echo("No themes found.")
        return
    click.echo("Available themes:")
    for t in themes:
        click.echo(f"  - {t}")


@cli.command()
@click.argument("name", type=click.Choice(get_themes()))
def apply(name):
    """Apply a theme by name"""
    with open(THEMES_DIR / f"{name}.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    wallpapers.set(data["wallpaper"])
    nvim.set_theme(data["nvim_theme"])


if __name__ == "__main__":
    cli()
