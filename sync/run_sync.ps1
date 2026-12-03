# 力扣每日自动同步入口 - 由 Windows 任务计划以当前用户身份调用
# 原生进程运行, 不经 DSH 沙箱, 可直接写仓库; 幂等, 重复跑安全
$ErrorActionPreference = 'Continue'
$repo  = Split-Path -Parent $PSScriptRoot          # ...\leetcode
# python 候选: DSH 运行时优先, 其后系统 PATH
$pys = @(
  'C:\Users\Acuker\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
)
$cmd = Get-Command python.exe -ErrorAction SilentlyContinue
if ($cmd) { $pys += $cmd.Source }
$py = $pys | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $py) { Write-Output 'NO_PYTHON'; exit 3 }

$log = Join-Path $PSScriptRoot 'last_run.log'
"===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') run start =====" | Out-File -FilePath $log -Encoding utf8
& $py (Join-Path $PSScriptRoot 'leetcode_sync.py') --repo $repo *>> $log
$code = $LASTEXITCODE
"===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') exit $code =====" | Out-File -FilePath $log -Encoding utf8 -Append
exit $code
