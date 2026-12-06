# Download comment attachments listed in data/raw/attachment_manifest.csv (status pending/clicked) into data/attachments.
# Plain Invoke-WebRequest, one request at a time with a delay; skips files already present. Writes data/raw/download_log.csv.
param([string]$Root = (Split-Path -Parent $PSScriptRoot), [int]$DelayMs = 1200)
$dest = Join-Path $Root 'data\attachments'
New-Item -ItemType Directory -Force $dest | Out-Null
$rows = Import-Csv (Join-Path $Root 'data\raw\attachment_manifest.csv') | Where-Object { $_.status -in 'pending','clicked' -and $_.href }
# one file per attachment: prefer pdf; otherwise take whatever format exists
$groups = $rows | Group-Object { ($_.href -replace '\.\w+$','') }
$log = @()
foreach ($g in $groups) {
    $pick = $g.Group | Where-Object { $_.href -match '\.pdf$' } | Select-Object -First 1
    if (-not $pick) { $pick = $g.Group | Select-Object -First 1 }
    $m = [regex]::Match($pick.href, '/(USCBP-2026-1058-\d{4})/(attachment_\d+\.\w+)$')
    if (-not $m.Success) { continue }
    $name = "$($m.Groups[1].Value)_$($m.Groups[2].Value)"
    $out = Join-Path $dest $name
    if ((Test-Path $out) -and ((Get-Item $out).Length -gt 0)) { $log += [pscustomobject]@{file=$name;status='already_present';bytes=(Get-Item $out).Length}; continue }
    $ok = $false
    foreach ($try in 1..4) {
        try {
            Invoke-WebRequest -Uri $pick.href -UseBasicParsing -OutFile $out -TimeoutSec 120 | Out-Null
            $ok = $true; break
        } catch { Start-Sleep -Seconds (3 * $try) }
    }
    if ($ok) { $log += [pscustomobject]@{file=$name;status='downloaded';bytes=(Get-Item $out).Length} }
    else { if (Test-Path $out) { Remove-Item $out }; $log += [pscustomobject]@{file=$name;status='failed';bytes=0} }
    Start-Sleep -Milliseconds $DelayMs
}
$log | Export-Csv (Join-Path $Root 'data\raw\download_log.csv') -NoTypeInformation
$log | Group-Object status | ForEach-Object { "$($_.Name): $($_.Count)" }
