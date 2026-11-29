---
name: silent-process-launcher
description: Start one explicitly selected local Windows background executable and report its managed PID and exit code. Use for visible, auditable noninteractive jobs.
---

Choose the executable and its arguments explicitly. Keep the launcher alive while the child runs and use one named task key per managed job. The example rejects concurrent use of that key, reports the child PID and only waits for the exact managed child. The launcher returns buffered output and errors on completion. Use it for bounded-output jobs.

From the skill folder run `pwsh -NoProfile -File scripts/run-job.ps1 -TaskKey sample -ExecutablePath <your-exe>`. Use an absolute path, and only arguments the executable normally accepts.
