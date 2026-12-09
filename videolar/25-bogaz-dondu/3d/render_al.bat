@echo off
REM Bilinmeyenin Pesinde - 25 Bogaz Dondu: 3D render (Blender 4.5, EEVEE)
REM Blender baska klasordeyse asagidaki yolu duzelt.
set BLENDER="C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"
cd /d "%~dp0"
if not exist render mkdir render
echo Render basladi: %time%
%BLENDER% -b -P sahne.py -- eevee video
echo Render bitti: %time%
echo.
echo Cikti: render\bogaz3d.mp4  -- GitHub Desktop ile Commit + Push yap.
pause
