@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo 正在启动迷你游戏厅...
echo.
python serve.py 2>nul
if errorlevel 1 (
  echo 未检测到 Python，尝试使用 npx...
  npx -y serve -l 8080 .
  if errorlevel 1 (
    echo 请安装 Python 3 或 Node.js 后重试。
    pause
  )
)
pause
