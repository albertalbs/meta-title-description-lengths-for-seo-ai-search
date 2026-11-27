@echo off
rem Double-click installer for the meta-title-description-sop agent skill (Windows).
rem Runs install.ps1 from this folder. Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips). License: Apache 2.0.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1" %*
pause
