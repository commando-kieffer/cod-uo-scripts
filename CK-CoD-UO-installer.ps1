try {
    $tls12 = [Net.SecurityProtocolType]::Tls12
    $tls13 = $null

    if ([Enum]::GetNames([Net.SecurityProtocolType]) -contains 'Tls13') {
        $tls13 = [Net.SecurityProtocolType]::Tls13
    }

    if ($tls13) {
        [Net.ServicePointManager]::SecurityProtocol = $tls12 -bor $tls13
    } else {
        [Net.ServicePointManager]::SecurityProtocol = $tls12
    }
}
catch {
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
}

# -----------------------------
# URLs and paths
# -----------------------------
$zipUrl = "https://zeus.commandokieffer.com/downloads/cods/Call-of-Duty-UO-2026.zip"

$desktopPath = [Environment]::GetFolderPath("Desktop")
$zipPath     = Join-Path $desktopPath "Call-of-Duty-UO-archive.zip"
$extractPath = Join-Path $desktopPath "CK-CoD-UO"

# -----------------------------
# Download using BITS
# -----------------------------
$downloaded = $false

try {
    Start-BitsTransfer `
        -Source $zipUrl `
        -Destination $zipPath `
        -Priority Foreground `
        -ErrorAction Stop

    $downloaded = $true
}
catch {
    Write-Warning "Le téléchargement BITS a échoué, utilisation de cURL en dernier recours..."
}

# -----------------------------
# Fallback: curl.exe (Windows built-in)
# -----------------------------
if (-not $downloaded) {
    if (Get-Command curl.exe -ErrorAction SilentlyContinue) {
        curl.exe -L --fail --progress-bar $zipUrl -o $zipPath
        $downloaded = $true
    }
    else {
        throw "Le téléchargement cURL a échoué, téléchargement impossible."
    }
}

# -----------------------------
# Extract ZIP
# -----------------------------
if (-not (Test-Path $extractPath)) {
    New-Item -ItemType Directory -Path $extractPath | Out-Null
}

Expand-Archive -Path $zipPath -DestinationPath $extractPath -Force

# -----------------------------
# Open File Explorer
# -----------------------------
Start-Process explorer.exe $extractPath