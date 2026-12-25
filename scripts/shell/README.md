# Icon conversion helpers

These scripts convert an image into a Windows `.ico` file for a desktop
shortcut. They preserve transparency and fit the full input image inside a
square canvas. They do not remove a background or identify people in a photo;
prepare a cropped/cutout PNG first when only a subject should appear.

## PowerShell on Windows

The PowerShell script uses the Windows `System.Drawing` assembly and needs no
Python installation. From PowerShell, run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\make_ico.ps1 `
  -InputPath "$env:USERPROFILE\Pictures\people-cutout.png" `
  -OutputPath "$env:USERPROFILE\Pictures\SiteAnalytics.ico"
```

It writes a 256 × 256 ICO containing a PNG image with transparency.

## Python

The Python script requires Pillow:

```powershell
py -m pip install --user Pillow
py .\make_ico.py "$env:USERPROFILE\Pictures\people-cutout.png" `
  "$env:USERPROFILE\Pictures\SiteAnalytics.ico"
```

The Python script writes several standard icon sizes from 16 × 16 through
256 × 256. It can also run on Linux with Python 3 and Pillow installed.
