$ErrorActionPreference = "Continue"
Write-Host "=== GLOBAL AI WORLD / LOCAL AI HOST CHECK ===" -ForegroundColor Cyan
Write-Host ""
$git = Get-Command git -ErrorAction SilentlyContinue
$py = Get-Command python -ErrorAction SilentlyContinue
$ff = Get-Command ffmpeg -ErrorAction SilentlyContinue
if ($git) { git --version } else { Write-Host "Git: NOT FOUND" -ForegroundColor Yellow }
if ($py) { python --version } else { Write-Host "Python: NOT FOUND" -ForegroundColor Yellow }
if ($ff) { ffmpeg -version | Select-Object -First 1 } else { Write-Host "FFmpeg: NOT FOUND" -ForegroundColor Yellow }
Write-Host ""
$nvsmi = Get-Command nvidia-smi -ErrorAction SilentlyContinue
if ($nvsmi) {
  nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
} else {
  Write-Host "NVIDIA driver / nvidia-smi: NOT FOUND" -ForegroundColor Red
  Write-Host "Install the official NVIDIA driver, reboot, then run this check again."
}
Write-Host ""
Write-Host "ComfyUI API check:"
try {
  $r = Invoke-WebRequest -Uri "http://127.0.0.1:8188/system_stats" -TimeoutSec 3
  Write-Host "ComfyUI is responding at http://127.0.0.1:8188" -ForegroundColor Green
} catch {
  Write-Host "ComfyUI is not running yet (this is expected on first setup)." -ForegroundColor Yellow
}
Write-Host ""
Write-Host "Do not download a video model until GPU model and VRAM are confirmed."
