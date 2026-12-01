param([switch]$SquaresOnly)
$ErrorActionPreference = 'Stop'

Add-Type -Path (Join-Path $PSScriptRoot 'verify_grid_totals.cs')

if (-not $SquaresOnly) {
    [GridSnakeTotals]::Verify(1, 1, 1, 1)
    [GridSnakeTotals]::Verify(4, 4, 11, 84)
    [GridSnakeTotals]::Verify(9, 9, 53, 16)
    [GridSnakeTotals]::Verify(11, 5, 37, 6)
    [GridSnakeTotals]::Verify(12, 5, 40, 6)
    [GridSnakeTotals]::Verify(11, 10, 71, 64)
    [GridSnakeTotals]::Verify(12, 11, 86, 8)
}

[GridSnakeTotals]::Verify(11, 11, 77, 2352)
[GridSnakeTotals]::Verify(12, 12, 92, 1152)
