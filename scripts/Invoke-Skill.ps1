<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-cit-loss-carryforward-032.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-cit-loss-carryforward-032'
)

$ErrorActionPreference = 'Stop'
$SkillId = '038'
$SkillSlug = 'tax-cit-loss-carryforward-032'
$RepoUrl = 'https://github.com/vbc-official/tax-cit-loss-carryforward-032.git'

$RequiredInputs = @(
    @{ Field = 'Tờ khai 03/TNDN 5 năm gần nhất'; Detail = 'Số lỗ phát sinh tại chỉ tiêu C1/B12 của các năm T-5, T-4, T-3, T-2, T-1.' },
    @{ Field = 'Biên bản thanh tra/kiểm tra thuế'; Detail = 'Số lỗ được cơ quan thuế chấp nhận điều chỉnh (nếu năm trước đã có quyết định xử lý).' },
    @{ Field = 'Thu nhập chịu thuế năm nay'; Detail = 'Chỉ tiêu C1 dương của hoạt động SXKD và hoạt động chuyển nhượng BĐS (nếu có).' },
    @{ Field = 'Phụ lục 03-2/TNDN năm trước'; Detail = 'Số lỗ đã chuyển trong các năm trước để tính ra số lỗ còn lại được chuyển tiếp.' }
)
$Checklist = @(
    'Phụ lục 03-2/TNDN hoàn chỉnh khớp với Chỉ tiêu C3a trên Tờ khai 03/TNDN.',
    'Bảng theo dõi lịch sử phát sinh và sử dụng lỗ 5 năm (có cột điều chỉnh theo Biên bản thanh tra).',
    'Bút toán kiểm tra đối chiếu giữa Lỗ kế toán và Lỗ tính thuế từng năm.',
    'Xác nhận số lỗ hết hạn 5 năm không còn giá trị chuyển tiếp.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kết chuyển lỗ 5 năm liên tục và lập Phụ lục 03-2/TNDN'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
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
