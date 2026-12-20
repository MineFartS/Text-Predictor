@echo off

for %%I in ("%~dp0.") do set "DirName=%%~nxI"

pip install -r "%~dp0\requirements.txt"

pushd "%~dp0\.."
python -m %DirName% %*
popd
