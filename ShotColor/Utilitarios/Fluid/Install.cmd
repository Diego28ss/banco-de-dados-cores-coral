@echo off
echo install

if exist "C:\Users\Public" GOTO WIN7




:WIN_XP

if exist "C:\Arquivos de Programas\Fluid Management\IDDdvx\87140012_COORD_DVX_PUMP.BIN" GOTO INSTALL_AT1500_AIO_RAIO_XP


:INSTALL_AT1500_DUAL_XP

Echo Selecionado AT1500 DUAL BOARD
rem cls
rd /q /s "C:\Arquivos de Programas\Fluid Management\IDDdvx\FMLIB" 
ECHO Copying files
XCOPY .\AT1500_DUAL  "C:\Arquivos de Programas\Fluid Management\IDDdvx" /e /y
GOTO EXIT


:INSTALL_AT1500_AIO_RAIO_XP

Echo Selecionado AT1500 AIO/RAIO
rem cls
rd /q /s "C:\Arquivos de Programas\Fluid Management\IDDdvx\FMLIB" 
ECHO Copying files
XCOPY .\AT1500_AIO_RAIO  "C:\Arquivos de Programas\Fluid Management\IDDdvx" /e /y
GOTO EXIT




:WIN7


if exist "C:\Program Files\Fluid Management\IDDdvx\87140012_COORD_DVX_PUMP.BIN" GOTO INSTALL_AT1500_AIO_RAIO_WIN7


:INSTALL_AT1500_DUAL_WIN7

Echo Selecionado AT1500 DUAL BOARD
rem cls
rd /q /s "C:\Program Files\Fluid Management\IDDdvx\FMLIB" 
ECHO Copying files
XCOPY .\AT1500_DUAL  "C:\Program Files\Fluid Management\IDDdvx" /e /y
GOTO EXIT


:INSTALL_AT1500_AIO_RAIO_WIN7

Echo Selecionado AT1500 AIO/RAIO
rem cls
rd /q /s "C:\Program Files\Fluid Management\IDDdvx\FMLIB" 
ECHO Copying files
XCOPY .\AT1500_AIO_RAIO  "C:\Program Files\Fluid Management\IDDdvx" /e /y
GOTO EXIT


:EXIT
SET fm_temp_pgfils=

ECHO.
