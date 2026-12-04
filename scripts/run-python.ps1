# Run an installed Python 3.11+ without changing PATH or downloading a runtime.
# Examples (from the repo root):
#   .\scripts\run-python.ps1 brainova.py doctor
#   .\scripts\run-python.ps1 scripts/pixel_agents.py watch --port 3100

$ErrorActionPreference = 'Stop'
$brainovaArguments = @($args)

function Test-BrainovaPython {
    param([string]$Executable, [string[]]$Prefix = @())
    try {
        & $Executable @Prefix -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' 2>$null | Out-Null
        return $LASTEXITCODE -eq 0
    } catch {
        return $false
    }
}

$brainovaPython = $null
$brainovaPrefix = @()
foreach ($brainovaName in @('python', 'python3', 'py')) {
    $brainovaCommands = @(Get-Command $brainovaName -CommandType Application -All -ErrorAction SilentlyContinue)
    foreach ($brainovaCommand in $brainovaCommands) {
        # Windows Store aliases are not Python installations; do not open the Store.
        if ($brainovaCommand.Source -match '[\\/]Microsoft[\\/]WindowsApps[\\/]') {
            continue
        }
        $brainovaCandidatePrefix = @()
        if ($brainovaName -eq 'py') {
            $brainovaCandidatePrefix = @('-3')
        }
        if (Test-BrainovaPython -Executable $brainovaCommand.Source -Prefix $brainovaCandidatePrefix) {
            $brainovaPython = $brainovaCommand.Source
            $brainovaPrefix = $brainovaCandidatePrefix
            break
        }
    }
    if ($brainovaPython) { break }
}

if (-not $brainovaPython) {
    $brainovaUv = Get-Command uv -CommandType Application -ErrorAction SilentlyContinue
    if ($brainovaUv) {
        try {
            $brainovaFound = @(& $brainovaUv.Source --no-config python find --offline --no-python-downloads '>=3.11' 2>$null)
            if ($LASTEXITCODE -eq 0 -and $brainovaFound.Count -eq 1) {
                $brainovaCandidate = $brainovaFound[0].Trim()
                if (Test-BrainovaPython -Executable $brainovaCandidate) {
                    $brainovaPython = $brainovaCandidate
                }
            }
        } catch {
            # No usable uv-managed runtime; report the missing prerequisite below.
        }
    }
}

if (-not $brainovaPython) {
    [Console]::Error.WriteLine('Python 3.11+ was not found. Install Python or make an existing installation available via python, py or uv.')
    exit 1
}

& $brainovaPython @brainovaPrefix @brainovaArguments
exit $LASTEXITCODE
