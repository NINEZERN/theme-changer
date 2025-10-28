import json
import click
from pathlib import Path
import subprocess
from modules import wallpapers, nvim

THEMES_DIR = Path("themes")


def get_themes():
    return [f.stem for f in THEMES_DIR.glob("*.json")]


def set_nvim_theme(theme: str):
    config_path = Path.home() / ".config/nvim/lua/gdev/set.lua"
    lines = config_path.read_text().splitlines()
    lines[0] = f'vim.cmd.colorscheme("{theme}")'
    config_path.write_text("\n".join(lines) + "\n")
    print("Changed theme to " + theme)


def set_wallpaper(wsl_path: str):
    print(wsl_path)
    win_path = subprocess.check_output(["wslpath", "-w", wsl_path]).decode().strip()
    ps_script = f"""
$path = "{win_path}"
$code = @"
using System.Runtime.InteropServices;
public class Wallpaper {{
  public const int SetDesktopWallpaper = 20;
  public const int UpdateIniFile = 0x01;
  public const int SendWinIniChange = 0x02;
  [DllImport("user32.dll", SetLastError = true, CharSet = CharSet.Auto)]
  private static extern int SystemParametersInfo(int uAction, int uParam, string lpvParam, int fuWinIni);
  public static void SetWallpaper(string path) {{
    SystemParametersInfo(SetDesktopWallpaper, 0, path, UpdateIniFile | SendWinIniChange);
  }}
}}
"@
Add-Type -TypeDefinition $code
[Wallpaper]::SetWallpaper($path)
"""

    subprocess.run(
        ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", ps_script]
    )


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
    set_nvim_theme(data["nvim_theme"])


if __name__ == "__main__":
    cli()
