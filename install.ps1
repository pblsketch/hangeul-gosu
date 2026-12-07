# 한글 고수 한 줄 설치(윈도 PowerShell)
#   irm https://raw.githubusercontent.com/yoorrard/hangeul-gosu/main/install.ps1 | iex
# 받는 곳: %USERPROFILE%\.hangeul-gosu. 다시 실행하면 새 판으로 바꾼다.
$ErrorActionPreference = 'Stop'
$Dir = if ($env:HANGEUL_GOSU_DIR) { $env:HANGEUL_GOSU_DIR } else { Join-Path $HOME '.hangeul-gosu' }
$Repo = 'https://github.com/yoorrard/hangeul-gosu'
if (Get-Command git -ErrorAction SilentlyContinue) {
    if (Test-Path (Join-Path $Dir '.git')) { git -C $Dir pull --ff-only -q }
    else { if (Test-Path $Dir) { Remove-Item -Recurse -Force $Dir }; git clone -q --depth 1 $Repo $Dir }
} else {
    $Tmp = Join-Path $env:TEMP ('hangeul-gosu-' + [guid]::NewGuid())
    New-Item -ItemType Directory -Path $Tmp | Out-Null
    $Zip = Join-Path $Tmp 'skill.zip'
    Invoke-WebRequest -Uri "$Repo/releases/latest/download/hangeul-gosu.skill" -OutFile $Zip
    Expand-Archive -Path $Zip -DestinationPath $Tmp
    if (Test-Path $Dir) { Remove-Item -Recurse -Force $Dir }
    Copy-Item -Recurse (Join-Path $Tmp 'hangeul-gosu') $Dir
    Remove-Item -Recurse -Force $Tmp
}
$Script = Join-Path $Dir 'install.py'
function Find-Python { if (Get-Command py -ErrorAction SilentlyContinue) { 'py' } elseif (Get-Command python -ErrorAction SilentlyContinue) { 'python' } else { $null } }
$Py = Find-Python
if (-not $Py -and (Get-Command winget -ErrorAction SilentlyContinue)) {
    # 파이썬이 없으면 묻고 winget으로 설치한다(윈도 10·11에 들어 있는 설치 도구)
    $ans = Read-Host '파이썬이 없습니다. 지금 설치할까요? (Y/n)'
    if ($ans -eq '' -or $ans -match '^[Yy]') {
        winget install -e --id Python.Python.3.12 --accept-source-agreements --accept-package-agreements
        $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
        $Py = Find-Python
    }
}
if ($Py -eq 'py') { & py -3 $Script @args }
elseif ($Py -eq 'python') { & python $Script @args }
else { Write-Host '파이썬 3.10 이상이 필요합니다: https://www.python.org/downloads/ 에서 설치한 뒤 다시 실행해 주세요.'; exit 1 }
