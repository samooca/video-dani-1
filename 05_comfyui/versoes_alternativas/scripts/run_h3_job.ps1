param(
    [Parameter(Mandatory = $true)]
    [string]$WorkflowPath,

    [Parameter(Mandatory = $true)]
    [string]$OutputDestPath,

    [string]$AnchorPathsCsv = "",

    [string]$Subfolder = "dani_elza_alt",

    [string]$ComfyUrl = "http://127.0.0.1:8188",

    [string]$ComfyOutputRoot = "C:\Users\samoo\ComfyUI-Installs\Comfyui0826",

    [int]$TimeoutSeconds = 900,

    [string]$WaitOnlyPromptId = ""
)

$ErrorActionPreference = "Stop"

# 1. Confirm ComfyUI is reachable and belongs to Comfyui0826
$stats = Invoke-RestMethod -Uri "$ComfyUrl/system_stats" -TimeoutSec 5
$comfyProc = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'Comfyui0826' -and $_.CommandLine -match 'main\.py' }
if (-not $comfyProc) {
    throw "ComfyUI em $ComfyUrl nao confirmado como instancia Comfyui0826. Abortando."
}
Write-Host "[OK] ComfyUI $($stats.system.comfyui_version) confirmado em Comfyui0826 (PID $($comfyProc[0].ProcessId))."

if ($WaitOnlyPromptId) {
    $promptId = $WaitOnlyPromptId
    Write-Host "[WAIT] Aguardando prompt_id existente = $promptId"
} else {
    # 2. Confirm GPU queue is idle before submitting (1 job at a time)
    $queue = Invoke-RestMethod -Uri "$ComfyUrl/queue" -TimeoutSec 5
    if ($queue.queue_running.Count -gt 0 -or $queue.queue_pending.Count -gt 0) {
        throw "Fila do ComfyUI nao esta vazia (running=$($queue.queue_running.Count), pending=$($queue.queue_pending.Count)). Aguarde terminar antes de enviar novo job."
    }

    # 3. Upload anchor images via /upload/image
    $anchorList = @()
    if ($AnchorPathsCsv) {
        $anchorList = $AnchorPathsCsv.Split(',') | ForEach-Object { $_.Trim() } | Where-Object { $_ -ne "" }
    }
    foreach ($imgPath in $anchorList) {
        if (-not (Test-Path $imgPath)) { throw "Ancora nao encontrada: $imgPath" }
        $fileName = Split-Path $imgPath -Leaf
        $curlOut = & curl.exe -sS -X POST "$ComfyUrl/upload/image" `
            -F "image=@$imgPath;filename=$fileName" `
            -F "subfolder=$Subfolder" `
            -F "overwrite=true"
        if ($LASTEXITCODE -ne 0) { throw "Falha no upload de $imgPath" }
        Write-Host "[UPLOAD] $Subfolder/$fileName -> $curlOut"
    }

    # 4. Submit workflow to /prompt
    $wfJson = Get-Content -Path $WorkflowPath -Raw -Encoding UTF8
    $payloadObj = @{ prompt = ($wfJson | ConvertFrom-Json) }
    $payloadJson = $payloadObj | ConvertTo-Json -Depth 20 -Compress
    $tmpPayload = [System.IO.Path]::GetTempFileName()
    [System.IO.File]::WriteAllText($tmpPayload, $payloadJson, (New-Object System.Text.UTF8Encoding($false)))
    $rawLines = & curl.exe -sS -w "`nHTTP_CODE:%{http_code}" -X POST "$ComfyUrl/prompt" -H "Content-Type: application/json; charset=utf-8" --data-binary "@$tmpPayload"
    Remove-Item $tmpPayload -Force -ErrorAction SilentlyContinue
    $rawResp = ($rawLines -join "`n")
    $parts = $rawResp -split "`nHTTP_CODE:"
    $bodyStr = $parts[0]
    $httpCode = if ($parts.Length -gt 1) { $parts[1].Trim() } else { "0" }
    if ($httpCode -ne "200") {
        throw "Erro ao submeter workflow (HTTP $httpCode): $bodyStr"
    }
    $resp = $bodyStr | ConvertFrom-Json
    $promptId = $resp.prompt_id
    Write-Host "[QUEUED] prompt_id = $promptId"
}

# 5. Wait for completion
$sw = [System.Diagnostics.Stopwatch]::StartNew()
$historyEntry = $null
while ($sw.Elapsed.TotalSeconds -lt $TimeoutSeconds) {
    Start-Sleep -Seconds 3
    $hist = Invoke-RestMethod -Uri "$ComfyUrl/history/$promptId" -TimeoutSec 10
    if ($hist.PSObject.Properties.Name -contains $promptId) {
        $historyEntry = $hist.$promptId
        break
    }
}
if (-not $historyEntry) {
    throw "Timeout apos $TimeoutSeconds s aguardando prompt_id=$promptId."
}

$statusStr = $historyEntry.status.status_str
Write-Host "[DONE] status=$statusStr | elapsed=$([math]::Round($sw.Elapsed.TotalSeconds, 1))s"
if ($statusStr -ne "success") {
    $msgs = $historyEntry.status.messages | ConvertTo-Json -Depth 6 -Compress
    throw "Execucao falhou ($statusStr): $msgs"
}

# 6. Locate saved video and copy to OutputDestPath
$foundFile = $null
foreach ($nodeProp in $historyEntry.outputs.PSObject.Properties) {
    $nodeOut = $nodeProp.Value
    foreach ($arrName in @("images", "gifs", "videos")) {
        if ($nodeOut.PSObject.Properties.Name -contains $arrName) {
            foreach ($item in $nodeOut.$arrName) {
                if ($item.filename -match '\.mp4$') {
                    $sub = if ($item.subfolder) { $item.subfolder } else { "" }
                    $foundFile = Join-Path (Join-Path $ComfyOutputRoot $sub) $item.filename
                    break
                }
            }
        }
        if ($foundFile) { break }
    }
    if ($foundFile) { break }
}

if (-not $foundFile -or -not (Test-Path $foundFile)) {
    $outDump = $historyEntry.outputs | ConvertTo-Json -Depth 8
    throw "Nao foi possivel localizar o MP4 de saida. Outputs: $outDump"
}

$destDir = Split-Path $OutputDestPath -Parent
if (-not (Test-Path $destDir)) { New-Item -ItemType Directory -Force -Path $destDir | Out-Null }
Copy-Item -Path $foundFile -Destination $OutputDestPath -Force
Write-Host "[COPIED] $foundFile -> $OutputDestPath"

# 7. Run ffprobe summary
Write-Host "--- FFPROBE ---"
& ffprobe -v error -show_entries format=duration,size,bit_rate -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,nb_frames -of json $OutputDestPath
