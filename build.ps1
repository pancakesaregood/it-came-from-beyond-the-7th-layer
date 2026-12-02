# Build It Came From Beyond the 7th Layer to EPUB, PDF, and the web page (output in .\dist).
# Requires: Python 3, pandoc. Optional: typst (PDF engine), mermaid-cli (diagrams).
# Usage:  .\build.ps1            (both)
#         .\build.ps1 -Epub      (EPUB only)
#         .\build.ps1 -Pdf       (PDF only)
#         .\build.ps1 -Lint      (house-style lint only)
param([switch]$Epub, [switch]$Pdf, [switch]$Lint)

Set-Location $PSScriptRoot
if ($Lint) { python scripts/lint.py; exit $LASTEXITCODE }

$buildArgs = @()
if ($Epub) { $buildArgs += '--epub' }
if ($Pdf) { $buildArgs += '--pdf' }
python scripts/build.py @buildArgs
exit $LASTEXITCODE
