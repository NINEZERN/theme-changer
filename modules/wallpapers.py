import subprocess


def set(wp_path: str):
    print(wp_path)
    win_path = subprocess.check_output(["wslpath", "-w", wp_path]).decode().strip()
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
