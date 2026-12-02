param([ValidateSet('smoke','baseline','load','stress','spike','soak','scalability','recovery')][string]$Profile='smoke')
$ErrorActionPreference='Stop'
Set-Location (Join-Path $PSScriptRoot '..')
$run = 'reports/' + $Profile + '-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff')
New-Item -ItemType Directory -Path $run | Out-Null
& jmeter -n -t "test-plans/$Profile.jmx" -l "$run/results.jtl" -e -o "$run/html" -j "$run/jmeter.log"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
py analytics.py "$run/results.jtl"
exit $LASTEXITCODE
