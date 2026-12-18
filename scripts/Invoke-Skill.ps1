<#
.SYNOPSIS
PowerShell runner for standalone skill repository pmg-stakeholder-alignment-one-pager.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pmg-stakeholder-alignment-one-pager'
)

$ErrorActionPreference = 'Stop'
$SkillId = '266'
$SkillSlug = 'pmg-stakeholder-alignment-one-pager'
$RepoUrl = 'https://github.com/vbc-official/pmg-stakeholder-alignment-one-pager.git'

$RequiredInputs = @(
    @{ Field = 'Decision Ask & Approvers'; Detail = 'Exact approval needed (budget, headcount, priority swap, go/no-go) and who holds decision authority.' },
    @{ Field = 'Problem & Opportunity Sizing'; Detail = 'Customer pain, market/revenue impact, and supporting data points.' },
    @{ Field = 'Proposed Path & Resource Cost'; Detail = 'High-level approach, timeline, team appetite, and cross-team dependencies.' },
    @{ Field = 'Key Risks & Trade-Offs'; Detail = 'What gets delayed if approved, plus top execution or market risks.' }
)
$Checklist = @(
    'Scannable 1-page executive proposal (500-700 words) with clear Decision Ask header.',
    'Evidence-backed Problem & Why Now section tied to company OKRs.',
    '3-option comparison table including Opportunity Cost and Risk Mitigations.',
    'Clear next milestone and named DRI upon approval.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Writing One-Page Executive Proposals for Cross-Team Alignment'
            Category = 'Product Management & Agile'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
