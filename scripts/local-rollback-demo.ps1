$ErrorActionPreference = "Stop"

$TestContainer = "house-price-rollback-test"
$RollbackImage = "house-price-api:1.0.4-secure"
$TestPort = 8003
$MaxAttempts = 30

Write-Host "`n=== LOCAL ROLLBACK DEMONSTRATION ===" -ForegroundColor Cyan

# Remove only the previous test container
docker rm -f $TestContainer 2>$null | Out-Null

# Simulate a failed deployment using a command that exits immediately
Write-Host "`n[1/4] Simulating failed deployment..." -ForegroundColor Yellow

docker run -d `
    --name $TestContainer `
    -p "${TestPort}:8080" `
    $RollbackImage `
    -c "raise SystemExit(1)"

if ($LASTEXITCODE -ne 0) {
    throw "Could not start the failure simulation container."
}

Start-Sleep -Seconds 3

$ContainerStatus = docker inspect $TestContainer --format '{{.State.Status}}'

if ($LASTEXITCODE -ne 0 -or $ContainerStatus -ne "exited") {
    docker logs $TestContainer
    throw "Failure simulation did not exit as expected. Status: $ContainerStatus"
}

Write-Host "Failed deployment detected. Container status: $ContainerStatus" -ForegroundColor Green

# Remove failed deployment
docker rm -f $TestContainer | Out-Null

# Roll back to the known-good image
Write-Host "`n[2/4] Rolling back to known-good image..." -ForegroundColor Yellow

docker run -d `
    --name $TestContainer `
    -p "${TestPort}:8080" `
    $RollbackImage

if ($LASTEXITCODE -ne 0) {
    throw "Could not start rollback image."
}

# Wait for API readiness
Write-Host "`n[3/4] Checking application health..." -ForegroundColor Yellow

$Healthy = $false

for ($Attempt = 1; $Attempt -le $MaxAttempts; $Attempt++) {
    try {
        $Health = Invoke-RestMethod `
            -Uri "http://localhost:${TestPort}/health" `
            -TimeoutSec 3

        if ($Health.status -eq "healthy") {
            $Healthy = $true
            Write-Host "Health check passed on attempt $Attempt." -ForegroundColor Green
            break
        }
    }
    catch {
        Write-Host "Attempt $Attempt/$MaxAttempts - waiting for API..."
    }

    Start-Sleep -Seconds 2
}

if (-not $Healthy) {
    docker logs $TestContainer
    throw "Rollback health verification failed."
}

# Verify prediction endpoint
Write-Host "`n[4/4] Testing prediction endpoint..." -ForegroundColor Yellow

$Body = @{
    area_sqft = 1200
    bedrooms  = 2
    age_years = 5
} | ConvertTo-Json

$Prediction = Invoke-RestMethod `
    -Uri "http://localhost:${TestPort}/predict" `
    -Method Post `
    -ContentType "application/json" `
    -Body $Body `
    -TimeoutSec 10

Write-Host "`nLOCAL ROLLBACK DEMONSTRATION PASSED" -ForegroundColor Green

Write-Host "`nHealth result:"
$Health | Format-List

Write-Host "Prediction result:"
$Prediction | Format-List
