$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$files = @(Get-ChildItem -LiteralPath $root -File -Filter '*.md') +
    @(Get-ChildItem -LiteralPath (Join-Path $root 'temas') -File -Filter '*.md')
$utf8 = New-Object System.Text.UTF8Encoding($false, $true)
$ids = @{}
$errors = New-Object System.Collections.Generic.List[string]
$count = 0
$maximum = 0
foreach ($file in $files) {
    $text = [System.IO.File]::ReadAllText($file.FullName, $utf8)
    foreach ($line in ($text -split '\r?\n')) {
        if ($line -match '^\| ([A-Z]+-\d{3}) \|') {
            $id = $Matches[1]
            if ($ids.ContainsKey($id)) { $errors.Add("ID repetido: $id") }
            $ids[$id] = $file.Name
            $cells = $line.Split('|')
            if ($cells.Count -ne 6) { $errors.Add("Columnas incorrectas: $id"); continue }
            $words = @(($cells[2].Trim() + ' ' + $cells[3].Trim()) -split '\s+').Count
            $maximum = [Math]::Max($maximum, $words)
            if ($words -gt 35) { $errors.Add("$id excede limite: $words palabras") }
            if ($cells[4] -notmatch '\.\./fuentes\.md#[a-z]\d+') { $errors.Add("Sin fuente: $id") }
            $count++
        }
    }
    foreach ($match in [regex]::Matches($text, '\[[^\]]+\]\(([^)]+)\)')) {
        $target = $match.Groups[1].Value
        if ($target -match '^[a-zA-Z]+:') { continue }
        $parts = $target.Split('#', 2)
        $relative = $parts[0].Replace('/', '\')
        $path = if ($relative) {
            [IO.Path]::GetFullPath((Join-Path $file.DirectoryName $relative))
        } else { $file.FullName }
        if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
            $errors.Add("Enlace roto en $($file.Name): $target")
            continue
        }
        if ($parts.Count -eq 2) {
            $dest = [IO.File]::ReadAllText($path, $utf8)
            $anchors = @()
            foreach ($heading in [regex]::Matches($dest, '(?m)^#{1,6}\s+(.+)\r?$')) {
                $anchor = $heading.Groups[1].Value.Trim().ToLowerInvariant()
                $anchor = $anchor -replace '[^\p{L}\p{N}_\s-]', ''
                $anchors += $anchor -replace '\s', '-'
            }
            if ($parts[1] -notin $anchors) { $errors.Add("Ancla rota en $($file.Name): $target") }
        }
    }
}
$sourcesText = [IO.File]::ReadAllText((Join-Path $root 'fuentes.md'), $utf8)
$sourceIds = @([regex]::Matches($sourcesText, '(?m)^### ([A-Z]\d+)\r?$') |
    ForEach-Object { $_.Groups[1].Value })
foreach ($duplicate in ($sourceIds | Group-Object | Where-Object Count -gt 1)) {
    $errors.Add("Fuente repetida: $($duplicate.Name)")
}
Write-Output "Documentos=$($files.Count); fichas=$count; fuentes=$($sourceIds.Count); max_palabras=$maximum"
if ($errors.Count) { $errors | Write-Output; throw "$($errors.Count) errores" }
Write-Output 'UTF-8, IDs, fuentes, enlaces, anclas y longitud: OK'
