# -*- coding: utf-8 -*-
"""Render every slide of a .pptx to PNG for visual verification.

Auto-detects the best renderer ALREADY INSTALLED and never installs anything.
Priority:
  1. Microsoft PowerPoint  — most accurate; matches what the user will see.
  2. LibreOffice           — fallback only. It strips weight words
     ("ExtraBold", "SemiBold") from font family names, so its typography is
     unreliable — treat its output with suspicion, verify weights elsewhere.

Usage:
  python render_pptx.py <deck.pptx> <output_dir>

If neither renderer is found it prints the per-OS install command and exits 2.

WHY detection comes first: do not install a renderer a machine already has.
A past run installed LibreOffice on a PC that already had PowerPoint — pure
waste. Always run this (it detects) BEFORE deciding to install anything; if it
reports PowerPoint found, never install LibreOffice.
"""
import os
import shutil
import subprocess
import sys
import tempfile

WIN = sys.platform.startswith("win")
MAC = sys.platform == "darwin"


def find_powerpoint():
    """Path/marker if Microsoft PowerPoint is installed, else None."""
    if WIN:
        import winreg
        key = r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\POWERPNT.EXE"
        for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
            try:
                with winreg.OpenKey(hive, key) as k:
                    path = winreg.QueryValueEx(k, None)[0]
                if path and os.path.isfile(path):
                    return path
            except OSError:
                continue
        return None
    if MAC:
        app = "/Applications/Microsoft PowerPoint.app"
        return app if os.path.isdir(app) else None
    return None  # no PowerPoint on Linux


def find_libreoffice():
    if WIN:
        for c in (r"C:\Program Files\LibreOffice\program\soffice.exe",
                  r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"):
            if os.path.isfile(c):
                return c
    if MAC:
        c = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
        if os.path.isfile(c):
            return c
    return shutil.which("soffice")


def render_powerpoint_windows(pptx, outdir):
    """Drive the installed PowerPoint via COM automation (PowerShell)."""
    ps = r'''param([string]$Src,[string]$Out)
$ppt = New-Object -ComObject PowerPoint.Application
$pres = $ppt.Presentations.Open($Src, $true, $false, $false)
$i = 1
foreach ($sl in $pres.Slides) {
    $sl.Export((Join-Path $Out ("slide_{0:D2}.png" -f $i)), "PNG", 1600, 900)
    $i++
}
$pres.Close(); $ppt.Quit()
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) | Out-Null
'''
    f = tempfile.NamedTemporaryFile("w", suffix=".ps1", delete=False)
    f.write(ps); f.close()
    try:
        subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
                        "-File", f.name, "-Src", os.path.abspath(pptx),
                        "-Out", os.path.abspath(outdir)],
                       check=True, capture_output=True, text=True)
    finally:
        os.unlink(f.name)


def render_powerpoint_mac(pptx, outdir):
    """Drive PowerPoint for Mac via AppleScript. Best-effort: the AppleScript
    export path is less battle-tested than the Windows COM path."""
    scpt = '''on run argv
    tell application "Microsoft PowerPoint"
        activate
        set thePres to open (item 1 of argv)
        save thePres in (item 2 of argv) as save as PNG
        close thePres saving no
        quit
    end tell
end run
'''
    f = tempfile.NamedTemporaryFile("w", suffix=".scpt", delete=False)
    f.write(scpt); f.close()
    try:
        subprocess.run(["osascript", f.name, os.path.abspath(pptx),
                        os.path.abspath(outdir)], check=True)
    finally:
        os.unlink(f.name)


def render_libreoffice(soffice, pptx, outdir):
    """Convert to PDF with LibreOffice, then rasterize pages with PyMuPDF."""
    subprocess.run([soffice, "--headless", "--norestore", "--convert-to", "pdf",
                    "--outdir", outdir, os.path.abspath(pptx)],
                   check=True, capture_output=True)
    pdf = os.path.join(outdir,
                       os.path.splitext(os.path.basename(pptx))[0] + ".pdf")
    try:
        import fitz  # PyMuPDF
    except ImportError:
        raise SystemExit("LibreOffice produced " + pdf + " but PyMuPDF is "
                         "missing. Run `pip install pymupdf`, or open the PDF.")
    doc = fitz.open(pdf)
    for i, page in enumerate(doc):
        page.get_pixmap(dpi=110).save(
            os.path.join(outdir, "slide_%02d.png" % (i + 1)))
    return len(doc)


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    pptx, outdir = sys.argv[1], sys.argv[2]
    if not os.path.isfile(pptx):
        raise SystemExit("not found: " + pptx)
    os.makedirs(outdir, exist_ok=True)

    if find_powerpoint():
        print("renderer: Microsoft PowerPoint")
        (render_powerpoint_windows if WIN else render_powerpoint_mac)(pptx, outdir)
        print("rendered slides ->", outdir)
        return

    soffice = find_libreoffice()
    if soffice:
        print("renderer: LibreOffice (FALLBACK — strips font weight names, so "
              "typography is unreliable; confirm weights another way)")
        n = render_libreoffice(soffice, pptx, outdir)
        print("rendered", n, "slides ->", outdir)
        return

    # Nothing installed. Guide the user; do NOT install anything here.
    sys.stderr.write(
        "No renderer found. Install ONE (prefer PowerPoint if the user "
        "already uses it):\n")
    if WIN:
        sys.stderr.write(
            "  PowerPoint  : install via your Microsoft 365 installer\n"
            "  LibreOffice : winget install TheDocumentFoundation.LibreOffice\n")
    elif MAC:
        sys.stderr.write(
            "  PowerPoint  : brew install --cask microsoft-powerpoint\n"
            "  LibreOffice : brew install --cask libreoffice\n")
    else:
        sys.stderr.write(
            "  LibreOffice : sudo apt install libreoffice  (or your pkg mgr)\n")
    sys.exit(2)


if __name__ == "__main__":
    main()
