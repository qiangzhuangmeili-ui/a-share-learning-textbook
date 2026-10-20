#Requires -Version 5.1
<#
导入已下载的 stock-learning-platform-starter-v0.2.zip
只将内容推送到新分支并创建PR，不自动合并。
用法：
  powershell -ExecutionPolicy Bypass -File scripts/import-v02.ps1 -ZipPath "$env:USERPROFILE\Downloads\stock-learning-platform-starter-v0.2.zip"
#>
param(
    [Parameter(Mandatory=$true)][string]$ZipPath
)
$ErrorActionPreference = 'Stop'
$repo = 'qiangzhuangmeili-ui/a-share-learning-textbook'
$branch = 'import/starter-v0.2'
if (-not (Test-Path -LiteralPath $ZipPath -PathType Leaf)) { throw "找不到ZIP: $ZipPath" }
foreach($cmd in @('git','gh','python')) {
    if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) { throw "缺少工具: $cmd" }
}
$temp = Join-Path ([IO.Path]::GetTempPath()) ("stock-curriculum-" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $temp | Out-Null
try {
    $extract = Join-Path $temp 'extracted'
    Expand-Archive -LiteralPath $ZipPath -DestinationPath $extract -Force
    $source = Join-Path $extract 'a-share-learning-textbook'
    if (-not (Test-Path (Join-Path $source 'PROJECT_PLAN.md'))) {
        throw 'ZIP目录不符合已知V0.2格式，请手动检查来源后再导入'
    }
    $target = Join-Path $temp 'repo'
    gh repo clone $repo $target | Out-Host
    if ($LASTEXITCODE -ne 0) { throw '克隆仓库失败' }
    Push-Location $target
    try {
        git checkout -b $branch | Out-Host
        if ($LASTEXITCODE -ne 0) { throw '创建分支失败' }
        Get-ChildItem -LiteralPath $source -Force | ForEach-Object {
            Copy-Item -LiteralPath $_.FullName -Destination $target -Force -Recurse
        }
        python scripts/validate_curriculum.py | Out-Host
        if ($LASTEXITCODE -ne 0) { throw '课程图谱检查失败；未推送分支' }
        git add -A
        git diff --cached --stat | Out-Host
        if ((git diff --cached --name-only | Measure-Object -Line).Lines -eq 0) {
            Write-Host '无需导入：没有新文件差异'
            return
        }
        git commit -m "Import V0.2 complete textbook starter" | Out-Host
        if ($LASTEXITCODE -ne 0) { throw '提交失败' }
        git push -u origin $branch | Out-Host
        if ($LASTEXITCODE -ne 0) { throw '推送失败' }
        gh pr create --base main --head $branch --title "Import full V0.2 curriculum starter" --body "Closes #1 after review. Includes V0.2 sources, nodes, edges, role prompts. Does not automatically merge." | Out-Host
        Write-Host '已创建导入PR，请在GitHub上审核差异后手动合并；不会自动覆盖main。'
    } finally { Pop-Location }
} finally {
    Remove-Item -LiteralPath $temp -Recurse -Force -ErrorAction SilentlyContinue
}
