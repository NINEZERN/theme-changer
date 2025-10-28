from pathlib import Path


def set_theme(theme: str):
    config_path = Path.home() / ".config/nvim/lua/gdev/set.lua"
    lines = config_path.read_text().splitlines()
    lines[0] = f'vim.cmd.colorscheme("{theme}")'
    config_path.write_text("\n".join(lines) + "\n")
    print("Changed theme to " + theme)
