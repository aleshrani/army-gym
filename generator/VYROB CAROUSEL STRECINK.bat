@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
cd /d "%~dp0"

echo ============================================
echo  Army Gym - render carouselu STRECINK
echo ============================================
echo.

set "PY="

rem --- 0) rucne zadana cesta z minula ----------------------------------------
if exist "python_path.txt" (
  set /p PYSAVED=<python_path.txt
  if exist "!PYSAVED!" set "PY=!PYSAVED!"
)

rem --- 1) je python nebo py primo v PATH? -----------------------------------
if not defined PY (
  for %%C in (python.exe py.exe python3.exe) do (
    if not defined PY (
      for /f "delims=" %%P in ('where %%C 2^>nul') do (
        if not defined PY (
          echo %%P | find /i "WindowsApps" >nul || set "PY=%%P"
        )
      )
    )
  )
)

rem --- 2) registr: kazdy radne nainstalovany Python se sem zapise ------------
if not defined PY (
  echo Python neni v PATH, hledam ho v registru...
  for %%K in (HKCU HKLM) do (
    for /f "tokens=2,*" %%A in ('reg query "%%K\Software\Python\PythonCore" /s /v InstallPath 2^>nul ^| find "REG_SZ"') do (
      if not defined PY if exist "%%Bpython.exe" set "PY=%%Bpython.exe"
    )
  )
)

rem --- 3) obvykla mista vcetne Anacondy --------------------------------------
if not defined PY (
  echo Hledam na disku...
  for %%D in (
    "%LOCALAPPDATA%\Programs\Python"
    "%ProgramFiles%\Python312" "%ProgramFiles%\Python311" "%ProgramFiles%\Python310"
    "%USERPROFILE%\anaconda3" "%USERPROFILE%\miniconda3"
    "%ProgramData%\anaconda3" "%ProgramData%\miniconda3"
    "C:\Python312" "C:\Python311" "C:\Python310"
  ) do (
    if not defined PY (
      for /f "delims=" %%P in ('dir /b /s "%%~D\python.exe" 2^>nul') do (
        if not defined PY set "PY=%%P"
      )
    )
  )
)

rem --- 4) zeptat se rovnou --------------------------------------------------
if not defined PY (
  echo.
  echo Nenasel jsem Python automaticky, i kdyz ho mozna mas.
  echo Zjistis cestu tak, ze ve svem terminalu spustis:  where python
  echo.
  set /p PYASK="Vloz sem celou cestu k python.exe ^(nebo nech prazdne^): "
  if exist "!PYASK!" (
    set "PY=!PYASK!"
    echo !PYASK!>python_path.txt
    echo Ulozeno do python_path.txt, priste uz se ptat nebudu.
  )
)

rem --- 3) porad nic: nabidnout instalaci pres winget -------------------------
if not defined PY (
  echo.
  echo Python na tomhle pocitaci nemas.
  echo.
  echo Muzu ho doinstalovat prikazem:
  echo    winget install Python.Python.3.12
  echo.
  echo Nainstaluje se jen tobe ^(bez pravu spravce^), zabere asi 100 MB
  echo a nic jineho v systemu nemeni.
  echo.
  set /p OK="Nainstalovat ted? [a/n] "
  if /i not "!OK!"=="a" (
    echo.
    echo Ok, nic jsem neinstaloval. Bez Pythonu se slajdy vyrenderovat nedaji.
    echo.
    pause
    exit /b 1
  )
  echo.
  winget install --id Python.Python.3.12 -e --source winget --scope user --accept-package-agreements --accept-source-agreements
  echo.
  echo Hledam nove nainstalovany Python...
  for /f "delims=" %%P in ('dir /b /s "%LOCALAPPDATA%\Programs\Python\python.exe" 2^>nul') do set "PY=%%P"
)

if not defined PY (
  echo.
  echo Python se najit ani nainstalovat nepodarilo.
  echo Stahni ho rucne z https://www.python.org/downloads/
  echo a pri instalaci zaskrtni "Add python.exe to PATH".
  echo.
  pause
  exit /b 1
)

echo.
echo Python: !PY!
"!PY!" --version
echo.

echo Kontroluji Pillow...
"!PY!" -m pip install --quiet --disable-pip-version-check pillow
if errorlevel 1 (
  echo Instalace Pillow selhala. Zkus rucne: "!PY!" -m pip install pillow
  echo.
  pause
  exit /b 1
)
echo.

"!PY!" render_local.py strecink "C:\Users\Ales\Pictures\ARMY GYM\foto armygym\Fotografie\Army Gym carousel STRECINK"
if errorlevel 1 (
  echo.
  echo Render spadl. Zkopiruj mi sem tu chybovou hlasku vyse.
  echo.
  pause
  exit /b 1
)

echo.
echo ============================================
echo  Hotovo. Slajdy jsou ve slozce
echo  "Army Gym carousel STRECINK".
echo  Otevri _nahled_vsech_slajdu.png a posli mi ho.
echo ============================================
echo.
pause
