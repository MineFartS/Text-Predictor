@echo off

for %%I in ("%~dp0.") do set "DirName=%%~nxI"

pushd "%~dp0\.."
python -m %DirName% %*
popd
