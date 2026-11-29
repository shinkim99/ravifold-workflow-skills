[CmdletBinding()]
param(
  [Parameter(Mandatory)][string] $TaskKey,
  [Parameter(Mandatory)][string] $ExecutablePath,
  [string[]] $ChildArguments = @()
)

$ErrorActionPreference = 'Stop'
if ($TaskKey -notmatch '^[A-Za-z0-9_.-]{1,60}$' -or -not [IO.Path]::IsPathFullyQualified($ExecutablePath)) {
  throw 'Use a short task key and an absolute executable path.'
}
$exe = Get-Item -LiteralPath $ExecutablePath
if ($exe.PSIsContainer -or $exe.Extension -ne '.exe') { throw 'Select an executable file.' }
$key = 'Local\RavifoldJob.' + $TaskKey.ToLowerInvariant()
$mutex = [Threading.Mutex]::new($false, $key)
$owned = $false
try {
  try { $owned = $mutex.WaitOne(0) }
  catch [Threading.AbandonedMutexException] {
    $owned = $true
    throw 'The previous launcher ended unexpectedly. Check its child before retrying.'
  }
  if (-not $owned) { throw 'This task key is already active.' }
  $spec = [Diagnostics.ProcessStartInfo]::new($exe.FullName)
  $spec.UseShellExecute = $false
  $spec.CreateNoWindow = $true
  $spec.RedirectStandardOutput = $true
  $spec.RedirectStandardError = $true
  foreach ($argument in $ChildArguments) { $spec.ArgumentList.Add($argument) }
  $child = [Diagnostics.Process]::Start($spec)
  try {
    Write-Output "Managed PID $($child.Id)"
    $output = $child.StandardOutput.ReadToEndAsync()
    $errors = $child.StandardError.ReadToEndAsync()
    $child.WaitForExit()
    [Console]::Out.Write($output.GetAwaiter().GetResult())
    [Console]::Error.Write($errors.GetAwaiter().GetResult())
    $status = $child.ExitCode
  } finally { $child.Dispose() }
} finally {
  if ($owned) { $mutex.ReleaseMutex() }
  $mutex.Dispose()
}
exit $status
