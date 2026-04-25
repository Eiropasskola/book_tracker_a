@echo off
REM =====================================================================
REM Gramatu izsekotaja Windows EXE buvesanas skripts
REM =====================================================================
REM 
REM Lieto so skriptu, lai izveidotu BookTracker.exe failu.
REM Skripts:
REM   1. Parbaudis, vai venv ir aktivs
REM   2. Instales PyInstaller (ja vel nav)
REM   3. Iztiris vecos buves failus
REM   4. Buvee EXE no BookTracker.spec faila
REM   5. Paradis rezultata izmera un ce
REM 
REM Lietosana: dubultklik sis fails projekta sakne
REM           VAI komandrinda: build_windows.bat
REM =====================================================================

echo.
echo ============================================================
echo  Gramatu izsekotajs - Windows EXE buvesana
echo ============================================================
echo.

REM Parbaudi vai venv eksiste
if not exist "venv\Scripts\activate.bat" (
    echo [KLUDA] venv mape nav atrasta!
    echo Vispirms izveido virtual environment ar:
    echo     py -3.12 -m venv venv
    echo     venv\Scripts\activate
    echo     pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

REM Aktivize venv
echo [1/5] Aktivize virtual environment...
call venv\Scripts\activate.bat

REM Parbaudi Python versiju
python --version
echo.

REM Instale PyInstaller, ja vajag
echo [2/5] Parbauda PyInstaller...
python -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo PyInstaller nav instalets. Instale...
    pip install pyinstaller==6.3.0
    if errorlevel 1 (
        echo [KLUDA] PyInstaller instalesana neizdevas!
        pause
        exit /b 1
    )
) else (
    echo PyInstaller jau instalets.
)
echo.

REM Iztiri vecos buves failus
echo [3/5] Iztira vecos buves failus...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
echo.

REM Buvee EXE
echo [4/5] Buvee BookTracker.exe... (var aiznemt 2-5 min)
echo ============================================================
pyinstaller BookTracker.spec --clean --noconfirm
if errorlevel 1 (
    echo.
    echo [KLUDA] Buvesana neizdevas!
    pause
    exit /b 1
)
echo ============================================================
echo.

REM Paradi rezultatu
echo [5/5] Buvesana pabeigta!
echo.
if exist "dist\BookTracker.exe" (
    echo ============================================================
    echo  REZULTATS:
    echo ============================================================
    echo  Fails: %CD%\dist\BookTracker.exe
    for %%I in ("dist\BookTracker.exe") do echo  Izmers: %%~zI baiti
    echo.
    echo  Lai parbaudi:
    echo     dist\BookTracker.exe
    echo.
    echo  Lai izplatitu:
    echo     - Vienkarsi pievieno BookTracker.exe failu
    echo     - Lietotajam nav vajadzigs Python instalets
    echo ============================================================
) else (
    echo [KLUDA] BookTracker.exe netika izveidots!
)
echo.
pause
