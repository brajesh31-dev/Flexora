param(
    [Parameter(Mandatory)][string]$Baseline,
    [string]$Chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe',
    [switch]$AllowLayoutChanges
)
$ErrorActionPreference = 'Stop'
$project = Split-Path $PSScriptRoot -Parent
$profile = Join-Path $Baseline ('capture-' + [guid]::NewGuid())
$browser = Start-Process -FilePath $Chrome -ArgumentList @(
    '--headless', '--disable-gpu', '--hide-scrollbars', '--remote-debugging-port=0',
    ('--user-data-dir="' + $profile + '"'), 'about:blank'
) -WindowStyle Hidden -PassThru
$client = [Net.WebSockets.ClientWebSocket]::new()
$token = [Threading.CancellationToken]::None
try {
    $portFile = Join-Path $profile 'DevToolsActivePort'
    for ($attempt = 0; $attempt -lt 100 -and !(Test-Path $portFile); $attempt++) {
        Start-Sleep -Milliseconds 100
    }
    $port = (Get-Content $portFile)[0]
    $page = (Invoke-RestMethod "http://127.0.0.1:$port/json/list") | Where-Object type -eq page | Select-Object -First 1
    $null = $client.ConnectAsync([uri]$page.webSocketDebuggerUrl, $token).GetAwaiter().GetResult()
    $script:messageId = 0
    function Invoke-Browser([string]$Method, [hashtable]$Parameters = @{}) {
        $id = ++$script:messageId
        $request = ConvertTo-Json -InputObject @{ id = $id; method = $Method; params = $Parameters } -Depth 10 -Compress
        $payload = [ArraySegment[byte]]::new([Text.Encoding]::UTF8.GetBytes($request))
        $null = $client.SendAsync($payload, [Net.WebSockets.WebSocketMessageType]::Text, $true, $token).GetAwaiter().GetResult()
        $buffer = [byte[]]::new(65536)
        do {
            $stream = [IO.MemoryStream]::new()
            try {
                do {
                    $frame = $client.ReceiveAsync([ArraySegment[byte]]::new($buffer), $token).GetAwaiter().GetResult()
                    if ($frame.MessageType -eq 'Close') { throw 'Browser socket closed.' }
                    $stream.Write($buffer, 0, $frame.Count)
                } until ($frame.EndOfMessage)
                $response = [Text.Encoding]::UTF8.GetString($stream.ToArray()) | ConvertFrom-Json
            } finally { $stream.Dispose() }
        } until ($response.id -eq $id)
        if ($response.error) { throw $response.error.message }
        return $response.result
    }
    function Read-Page([string]$Expression) {
        (Invoke-Browser 'Runtime.evaluate' @{ expression = $Expression; returnByValue = $true }).result.value
    }
    function Open-Page([string]$File) {
        $url = ([uri]$File).AbsoluteUri
        $null = Invoke-Browser 'Page.navigate' @{url = $url}
        for ($attempt = 0; $attempt -lt 100; $attempt++) {
            $ready = Read-Page "location.href === '$url' && document.readyState === 'complete'"
            if ($ready) { return }
            Start-Sleep -Milliseconds 50
        }
        throw "Page did not finish loading: $url"
    }
    $destination = Join-Path $project 'docs/screenshots'
    $null = New-Item -ItemType Directory -Path $destination -Force
    foreach ($width in 320,375,425,768,1019,1020,1024,1440,1920) {
        $null = Invoke-Browser 'Emulation.setDeviceMetricsOverride' @{
            width = $width; height = 900; deviceScaleFactor = 1; mobile = $false
        }
        foreach ($variant in 'original','current') {
            $folder = if ($variant -eq 'original') { $Baseline } else { $project }
            Open-Page (Join-Path $folder 'index.html')
            $null = Invoke-Browser 'Runtime.evaluate' @{
                expression = 'Promise.all([...document.images].map(image => image.decode())).then(() => new Promise(resolve => setTimeout(resolve, 150)))'
                awaitPromise = $true
            }
            $metrics = Read-Page '({ width: innerWidth, mode: getComputedStyle(document.querySelector(".view-2")).flexDirection, height: document.querySelector("main").getBoundingClientRect().height, bottom: document.querySelector("main").getBoundingClientRect().bottom, scrollWidth: document.documentElement.scrollWidth, images: [...document.images].every(image => image.complete && image.naturalWidth > 0) })'
            $expected = if ($width -lt 1020) { 'column' } else { 'row' }
            if ($metrics.width -ne $width -or $metrics.mode -ne $expected -or !$metrics.images) {
                throw "Unexpected layout or broken image at ${width}px ($variant)."
            }
            if ($variant -eq 'original') {
                $originalMetrics = $metrics
            } elseif (!$AllowLayoutChanges -and ($metrics.height -ne $originalMetrics.height -or $metrics.scrollWidth -ne $originalMetrics.scrollWidth)) {
                throw "Original main geometry differs at ${width}px."
            }
            if ($metrics.scrollWidth -gt $width) { throw "Horizontal overflow at ${width}px ($variant)." }
            $capture = Invoke-Browser 'Page.captureScreenshot' @{
                format = 'png'; captureBeyondViewport = $true
                clip = @{x = 0; y = 0; width = $width; height = [Math]::Ceiling($metrics.bottom); scale = 1}
            }
            $path = if ($variant -eq 'original') { Join-Path $Baseline "exact-$width.png" } else { Join-Path $destination "$width.png" }
            [IO.File]::WriteAllBytes($path, [Convert]::FromBase64String($capture.data))
        }
        $before = (Get-FileHash (Join-Path $Baseline "exact-$width.png")).Hash
        $after = (Get-FileHash (Join-Path $destination "$width.png")).Hash
        $comparison = if ($before -eq $after) { 'PNG match' } else { 'PNG differs' }
        Write-Output "${width}px $($metrics.mode); document width $($metrics.scrollWidth)px; $comparison"
    }
    $null = Invoke-Browser 'Emulation.setDeviceMetricsOverride' @{
        width = 1200; height = 630; deviceScaleFactor = 1; mobile = $false
    }
    Open-Page (Join-Path $project 'brand/banner.svg')
    $capture = Invoke-Browser 'Page.captureScreenshot' @{ format = 'png' }
    [IO.File]::WriteAllBytes((Join-Path $project 'brand/social.png'), [Convert]::FromBase64String($capture.data))
} finally {
    $client.Dispose()
    if (!$browser.HasExited) { Stop-Process -Id $browser.Id }
}
