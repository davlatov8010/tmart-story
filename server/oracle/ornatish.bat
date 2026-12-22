@echo off
chcp 65001 >nul
title T-MART: Oracle serverga o'rnatish
cd /d "%~dp0"
set IP=92.6.25.191
set KEY=
for /f "delims=" %%k in ('dir /b /o-d ssh-key-*.key 2^>nul') do if not defined KEY set "KEY=%%k"
if not defined KEY echo XATO: ssh-key-....key fayli shu papkada emas. Uni shu papkaga qo'ying. & pause & exit /b 1
if not exist tmart.tgz echo XATO: tmart.tgz shu papkada emas. & pause & exit /b 1
set "K=%USERPROFILE%\.tmart.key"
if exist "%K%" del /f "%K%"
copy /y "%KEY%" "%K%" >nul
icacls "%K%" /inheritance:r /grant:r "%USERNAME%:F" >nul
echo Serverga yuborilmoqda...
scp -i "%K%" -o StrictHostKeyChecking=accept-new tmart.tgz ubuntu@%IP%:tmart.tgz
if errorlevel 1 echo XATO: serverga ulanib bo'lmadi. Skrinshot qiling. & pause & exit /b 1
ssh -t -i "%K%" ubuntu@%IP% "mkdir -p tmart && tar -xzf tmart.tgz -C tmart ./server/oracle && bash tmart/server/oracle/ornat.sh %IP%"
echo.
pause
