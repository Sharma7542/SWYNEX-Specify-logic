@echo off
setlocal
where iverilog >nul 2>nul
if errorlevel 1 (
  echo ERROR: Icarus Verilog (iverilog) is not installed or not on PATH.
  echo Install Icarus Verilog, reopen the terminal, and run this file again.
  exit /b 1
)
iverilog -g2012 -o sim.out rtl/digital_controller.v tb/tb_digital_controller.v
if errorlevel 1 exit /b 1
vvp sim.out
endlocal
