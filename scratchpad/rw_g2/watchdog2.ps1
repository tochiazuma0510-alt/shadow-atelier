# Watchdog: kill gap.exe if still running after 2 minutes.
$deadline = (Get-Date).AddMinutes(2)
while ((Get-Date) -lt $deadline) {
    $proc = Get-Process gap -ErrorAction SilentlyContinue
    if (-not $proc) {
        Write-Output "gap_exited"
        exit 0
    }
    Start-Sleep -Seconds 3
}
$proc = Get-Process gap -ErrorAction SilentlyContinue
if ($proc) {
    Write-Output "TIMEOUT_2MIN_KILLING"
    Stop-Process -Id $proc.Id -Force
} else {
    Write-Output "gap_exited_at_deadline"
}
