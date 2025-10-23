@echo off
echo Limpando arquivos temporários...
del /q /f /s %TEMP%\*
rd /s /q %TEMP%
md %TEMP%
echo Limpeza concluída.
pause