@echo off
rem Dispanser Kavsagi - SABIT SURELI plan, SUMO-GUI'de (saha talebinin %70'i, tohum 1)
cd /d "%~dp0"
start "" "%SUMO_HOME%\bin\sumo-gui.exe" -c gui_sabit_70.sumocfg --start
