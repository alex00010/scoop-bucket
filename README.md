# Scoop bucket for n1scan

[n1scan](https://github.com/alex00010/n1scan) finds N+1 and slow queries by watching your app's PostgreSQL traffic.

```powershell
scoop bucket add n1scan https://github.com/alex00010/scoop-bucket
scoop install n1scan/n1scan
```

Windows x64 and ARM64. The manifest installs the official release binaries and checks their SHA-256 from the release's `checksums.txt`.

The `update` workflow regenerates the manifest from the latest n1scan release every hour, installs it with Scoop on Windows, and commits it when it changed. If a new release has not arrived yet, run the workflow by hand (Actions → update → Run workflow).
