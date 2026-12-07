@echo off
REM Bilinmeyenin Pesinde - 3D kit demosu (Blender 4.5 LTS, EEVEE, GTX 1050 Ti)
REM Blender baska klasordeyse asagidaki yolu duzelt.
set BLENDER="C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"
cd /d "%~dp0"
if not exist render mkdir render
%BLENDER% -b -P demo_sahne.py -- eevee video
echo.
echo Bitti: render\demo.mp4
pause
