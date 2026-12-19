param([string]$RunId = "32553972302")
Set-Location "C:\Users\81905\Desktop\shadow-atelier"
Write-Host "GHA run $RunId live watch (30s interval) - Ctrl+C to stop" -ForegroundColor Cyan
gh run watch $RunId --interval 30
Write-Host ""
Write-Host "(run finished - this tab can be closed)" -ForegroundColor Yellow
