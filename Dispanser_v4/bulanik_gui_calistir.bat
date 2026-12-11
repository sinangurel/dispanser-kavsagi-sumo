@echo off
chcp 65001 >nul
rem Dispanser Kavsagi - BULANIK MANTIKLI UYARLAMALI sinyal, SUMO-GUI'de (saha talebinin %70'i, tohum 1)
rem Gerekli: SUMO 1.28 (SUMO_HOME tanimli) ve Python ("py").
cd /d "%~dp0"
echo Bulanik kontrolcu SUMO-GUI'de baslatiliyor... (pencere kendiliginden oynar)
py uyarlamali_kontrol.py --gui --mod bulanik --tohum 1 --olcek 0.7
echo.
echo Sonuclar: sonuclar\karsilastirma_gui.csv ve sonuclar\bulanik_o70_t1\
pause
