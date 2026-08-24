<#
    Klient-inventar - proof of concept for Fosen IKT

    Et ekte vindu (WinForms), ikke et konsollskript: samler inn hva maskinen vet om
    seg selv, viser det i en tabell, og kan lagre det som JSON eller HTML-rapport.

    Kjor med:
        powershell -ExecutionPolicy Bypass -File src\inventar.ps1

    Krever ingen administratorrettigheter og ingen moduler som maa installeres.
    Det som likevel krever admin blir hoppet over, og staar i lista nederst i vinduet.

    "Send til server" er avskrudd med vilje. Endepunktet settes i $Endepunkt under.
    Selve mottakssiden er ikke en oppgave for klienten - se nettside/videre/produksjon.md.

    MERK for vedlikehold: denne fila maa lagres som UTF-8 MED BOM, ellers tolker
    Windows PowerShell 5.1 norske tegn feil.
#>

[CmdletBinding()]
param(
    # Tomt = "send til server" er avskrudd. Fylles ut av Fosen IKT ved reell bruk.
    [string]$Endepunkt = ''
)

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()

# ----------------------------------------------------------------- innsamling

$script:HoppetOver = [System.Collections.Generic.List[string]]::new()

function Hent {
    <#  Kjorer en innsamling og svelger feil, slik at ett manglende felt ikke
        stopper hele rapporten. Det som feiler havner i "hoppet over"-lista. #>
    param(
        [Parameter(Mandatory)][string]$Navn,
        [Parameter(Mandatory)][scriptblock]$Kode
    )
    try {
        & $Kode
    } catch {
        $script:HoppetOver.Add("$Navn - $($_.Exception.Message)")
        $null
    }
}

function Get-Inventar {
    $script:HoppetOver.Clear()
    $data = [ordered]@{}

    $data['Maskin'] = Hent 'Maskinvare' {
        $cs  = Get-CimInstance Win32_ComputerSystem -ErrorAction Stop
        $bios = Get-CimInstance Win32_BIOS -ErrorAction Stop
        [ordered]@{
            'Maskinnavn'   = $env:COMPUTERNAME
            'Produsent'    = $cs.Manufacturer
            'Modell'       = $cs.Model
            'Serienummer'  = $bios.SerialNumber
            'BIOS-versjon' = $bios.SMBIOSBIOSVersion
            'Prosessorer'  = "$($cs.NumberOfProcessors) fysisk / $($cs.NumberOfLogicalProcessors) logisk"
            'RAM'          = '{0:N1} GB' -f ($cs.TotalPhysicalMemory / 1GB)
            'Domene'       = if ($cs.PartOfDomain) { $cs.Domain } else { 'ikke domenemedlem' }
            'Innlogget'    = $cs.UserName
        }
    }

    $data['Operativsystem'] = Hent 'Operativsystem' {
        $os = Get-CimInstance Win32_OperatingSystem -ErrorAction Stop
        $oppetid = (Get-Date) - $os.LastBootUpTime
        [ordered]@{
            'Navn'          = $os.Caption
            'Versjon'       = "$($os.Version) (build $($os.BuildNumber))"
            'Arkitektur'    = $os.OSArchitecture
            'Installert'    = $os.InstallDate.ToString('yyyy-MM-dd')
            'Sist startet'  = $os.LastBootUpTime.ToString('yyyy-MM-dd HH:mm')
            'Oppetid'       = '{0} dager, {1} timer' -f $oppetid.Days, $oppetid.Hours
            'Ledig minne'   = '{0:N1} GB' -f ($os.FreePhysicalMemory / 1MB)
        }
    }

    $data['Oppdateringer'] = Hent 'Oppdateringer' {
        $kb = Get-HotFix -ErrorAction Stop |
              Where-Object InstalledOn |
              Sort-Object InstalledOn -Descending
        $siste = $kb | Select-Object -First 1
        $res = [ordered]@{
            'Antall installert' = $kb.Count
            'Siste KB'          = if ($siste) { $siste.HotFixID } else { 'ukjent' }
            'Installert'        = if ($siste) { $siste.InstalledOn.ToString('yyyy-MM-dd') } else { 'ukjent' }
        }
        if ($siste) {
            $dager = [int]((Get-Date) - $siste.InstalledOn).TotalDays
            $res['Dager siden'] = $dager
        }
        $res
    }

    $data['Disker'] = Hent 'Disker' {
        $rad = [ordered]@{}
        Get-CimInstance Win32_LogicalDisk -Filter 'DriveType = 3' -ErrorAction Stop |
        ForEach-Object {
            $totalt = $_.Size / 1GB
            $ledig  = $_.FreeSpace / 1GB
            $pst    = if ($totalt) { $ledig / $totalt * 100 } else { 0 }
            $rad[$_.DeviceID] = '{0:N0} GB ledig av {1:N0} GB ({2:N0} %)' -f $ledig, $totalt, $pst
        }
        $rad
    }

    $data['Nettverk'] = Hent 'Nettverk' {
        $rad = [ordered]@{}
        Get-NetIPConfiguration -ErrorAction Stop |
        Where-Object { $_.IPv4Address -and $_.NetAdapter.Status -eq 'Up' } |
        ForEach-Object {
            $gw = if ($_.IPv4DefaultGateway) { $_.IPv4DefaultGateway.NextHop } else { 'ingen' }
            $rad[$_.InterfaceAlias] = '{0} - gw {1}' -f
                ($_.IPv4Address.IPAddress -join ', '), $gw
        }
        $rad
    }

    # Defender-modulen finnes ikke overalt, og enkelte felt krever admin.
    $data['Defender'] = Hent 'Defender' {
        $mp = Get-MpComputerStatus -ErrorAction Stop
        [ordered]@{
            'Sanntidsbeskyttelse' = if ($mp.RealTimeProtectionEnabled) { 'paa' } else { 'AV' }
            'Signaturversjon'     = $mp.AntivirusSignatureVersion
            'Signaturdato'        = $mp.AntivirusSignatureLastUpdated.ToString('yyyy-MM-dd HH:mm')
            'Dager gammel'        = [int]((Get-Date) - $mp.AntivirusSignatureLastUpdated).TotalDays
            'Sist skannet'        = if ($mp.QuickScanEndTime) { $mp.QuickScanEndTime.ToString('yyyy-MM-dd') } else { 'ukjent' }
        }
    }

    $data['Sertifikater'] = Hent 'Sertifikater' {
        $grense = (Get-Date).AddDays(90)
        $snart = Get-ChildItem Cert:\LocalMachine\My -ErrorAction Stop |
                 Where-Object { $_.NotAfter -le $grense }
        $rad = [ordered]@{ 'Utloper innen 90 dager' = $snart.Count }
        $snart | Sort-Object NotAfter | Select-Object -First 8 | ForEach-Object {
            $navn = if ($_.Subject.Length -gt 60) { $_.Subject.Substring(0, 60) + '...' } else { $_.Subject }
            $rad[$navn] = $_.NotAfter.ToString('yyyy-MM-dd')
        }
        $rad
    }

    $data['Programvare'] = Hent 'Programvare' {
        $stier = @(
            'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*'
            'HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*'
        )
        $prog = Get-ItemProperty $stier -ErrorAction SilentlyContinue |
                Where-Object DisplayName |
                Sort-Object DisplayName -Unique
        $rad = [ordered]@{ 'Antall installert' = $prog.Count }
        $prog | Where-Object InstallDate |
                Sort-Object InstallDate -Descending |
                Select-Object -First 5 | ForEach-Object {
            $rad["Nylig: $($_.DisplayName)"] = $_.DisplayVersion
        }
        $rad
    }

    [pscustomobject]@{
        Samlet      = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
        Maskinnavn  = $env:COMPUTERNAME
        Bruker      = $env:USERNAME
        Data        = $data
        HoppetOver  = @($script:HoppetOver)
    }
}

# ----------------------------------------------------------------- rapport

function Ut-Html {
    param([Parameter(Mandatory)]$Inventar)

    $enc = { param($t) [System.Web.HttpUtility]::HtmlEncode($t) }
    try { Add-Type -AssemblyName System.Web -ErrorAction Stop } catch {
        $enc = { param($t) ($t -replace '&', '&amp;' -replace '<', '&lt;' -replace '>', '&gt;') }
    }

    $bolker = foreach ($navn in $Inventar.Data.Keys) {
        $verdier = $Inventar.Data[$navn]
        if (-not $verdier) {
            "<h2>$(& $enc $navn)</h2><p class='hopp'>Ikke tilgjengelig paa denne maskinen.</p>"
            continue
        }
        $rader = foreach ($n in $verdier.Keys) {
            "<tr><td>$(& $enc $n)</td><td>$(& $enc $verdier[$n])</td></tr>"
        }
        "<h2>$(& $enc $navn)</h2><table>$($rader -join '')</table>"
    }

    $hoppet = if ($Inventar.HoppetOver.Count) {
        $li = foreach ($h in $Inventar.HoppetOver) { "<li>$(& $enc $h)</li>" }
        "<h2>Hoppet over</h2><ul class='hopp'>$($li -join '')</ul>"
    } else {
        "<h2>Hoppet over</h2><p class='hopp'>Ingenting - alt ble samlet inn.</p>"
    }

    @"
<!doctype html>
<html lang="nb"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Klient-inventar $($Inventar.Maskinnavn)</title>
<style>
:root{--pap:#F5F7F5;--flt:#fff;--lin:#D5DEDA;--lin2:#E4EAE7;--tx:#15211E;
--tx2:#4A5A55;--tx3:#71837D;--ak:#146356;
--mon:"Cascadia Mono",Consolas,ui-monospace,monospace}
@media(prefers-color-scheme:dark){:root{--pap:#0B1211;--flt:#121C1A;--lin:#2A3A35;
--lin2:#1F2D29;--tx:#E6EDEA;--tx2:#A8B8B3;--tx3:#7C8F89;--ak:#5CC9B1}}
*{box-sizing:border-box}
body{margin:0;background:var(--pap);color:var(--tx);font-size:15px;line-height:1.55;
font-family:"Segoe UI Variable Text","Segoe UI",system-ui,sans-serif}
.wrap{max-width:52rem;margin:0 auto;padding:2.5rem 1.5rem 4rem}
.eyebrow{font-family:var(--mon);font-size:.7rem;letter-spacing:.13em;
text-transform:uppercase;color:var(--ak);margin:0 0 .6rem}
h1{font-size:2rem;letter-spacing:-.02em;margin:0 0 .5rem}
h2{font-size:1.1rem;margin:2.2rem 0 .6rem;padding-bottom:.4rem;
border-bottom:1px solid var(--lin)}
.meta{color:var(--tx2);font-size:.92rem;margin:0}
table{width:100%;border-collapse:collapse;font-size:.92rem}
td{padding:.42rem .7rem;border-bottom:1px solid var(--lin2);vertical-align:top}
td:first-child{color:var(--tx2);width:42%}
td:last-child{font-family:var(--mon);font-size:.88rem}
tr:last-child td{border-bottom:none}
.hopp{color:var(--tx3);font-size:.9rem}
footer{margin-top:2.5rem;padding-top:1rem;border-top:1px solid var(--lin);
color:var(--tx3);font-size:.85rem}
</style></head><body><div class="wrap">
<p class="eyebrow">Klient-inventar &middot; Fosen IKT</p>
<h1>$(& $enc $Inventar.Maskinnavn)</h1>
<p class="meta">Samlet inn $($Inventar.Samlet) av $(& $enc $Inventar.Bruker)</p>
$($bolker -join '')
$hoppet
<footer>Laget av <code>inventar.ps1</code> - proof of concept. Ingen data er sendt noe sted.</footer>
</div></body></html>
"@
}

# ----------------------------------------------------------------- vindu

$vindu                 = New-Object System.Windows.Forms.Form
$vindu.Text            = 'Klient-inventar - Fosen IKT'
$vindu.Size            = New-Object System.Drawing.Size(880, 640)
$vindu.MinimumSize     = New-Object System.Drawing.Size(680, 460)
$vindu.StartPosition   = 'CenterScreen'
$vindu.BackColor       = [System.Drawing.Color]::FromArgb(245, 247, 245)
$vindu.Font            = New-Object System.Drawing.Font('Segoe UI', 9)

$topp             = New-Object System.Windows.Forms.Panel
$topp.Dock        = 'Top'
$topp.Height      = 76
$topp.BackColor   = [System.Drawing.Color]::White
$vindu.Controls.Add($topp)

$tittel           = New-Object System.Windows.Forms.Label
$tittel.Text      = 'Klient-inventar'
$tittel.Font      = New-Object System.Drawing.Font('Segoe UI Semibold', 15)
$tittel.ForeColor = [System.Drawing.Color]::FromArgb(21, 33, 30)
$tittel.Location  = New-Object System.Drawing.Point(18, 14)
$tittel.AutoSize  = $true
$topp.Controls.Add($tittel)

$undertittel           = New-Object System.Windows.Forms.Label
$undertittel.Text      = 'Samler inn hva denne maskinen vet om seg selv. Ingenting sendes noe sted.'
$undertittel.ForeColor = [System.Drawing.Color]::FromArgb(113, 131, 125)
$undertittel.Location  = New-Object System.Drawing.Point(20, 44)
$undertittel.AutoSize  = $true
$topp.Controls.Add($undertittel)

$bunn           = New-Object System.Windows.Forms.Panel
$bunn.Dock      = 'Bottom'
$bunn.Height    = 56
$bunn.BackColor = [System.Drawing.Color]::White
$vindu.Controls.Add($bunn)

function Ny-Knapp {
    param([string]$Tekst, [int]$X, [int]$Bredde = 130, [bool]$Primar = $false)
    $k              = New-Object System.Windows.Forms.Button
    $k.Text         = $Tekst
    $k.Location     = New-Object System.Drawing.Point($X, 13)
    $k.Size         = New-Object System.Drawing.Size($Bredde, 30)
    $k.FlatStyle    = 'Flat'
    $k.Cursor       = 'Hand'
    if ($Primar) {
        $k.BackColor              = [System.Drawing.Color]::FromArgb(20, 99, 86)
        $k.ForeColor              = [System.Drawing.Color]::White
        $k.FlatAppearance.BorderSize = 0
        $k.Font                   = New-Object System.Drawing.Font('Segoe UI Semibold', 9)
    } else {
        $k.BackColor = [System.Drawing.Color]::White
        $k.ForeColor = [System.Drawing.Color]::FromArgb(74, 90, 85)
        $k.FlatAppearance.BorderColor = [System.Drawing.Color]::FromArgb(213, 222, 218)
    }
    $bunn.Controls.Add($k)
    $k
}

$knSamle  = Ny-Knapp 'Samle inn'      18  130 $true
$knJson   = Ny-Knapp 'Lagre JSON'     158 120
$knHtml   = Ny-Knapp 'Lagre rapport'  286 130
$knSend   = Ny-Knapp 'Send til server' 424 140

$status           = New-Object System.Windows.Forms.Label
$status.Location  = New-Object System.Drawing.Point(578, 20)
$status.AutoSize  = $true
$status.ForeColor = [System.Drawing.Color]::FromArgb(113, 131, 125)
$status.Text      = 'Klar.'
$bunn.Controls.Add($status)

$tabell                       = New-Object System.Windows.Forms.DataGridView
$tabell.Dock                  = 'Fill'
$tabell.BackgroundColor       = [System.Drawing.Color]::FromArgb(245, 247, 245)
$tabell.BorderStyle           = 'None'
$tabell.ReadOnly              = $true
$tabell.AllowUserToAddRows    = $false
$tabell.AllowUserToResizeRows = $false
$tabell.RowHeadersVisible     = $false
$tabell.SelectionMode         = 'FullRowSelect'
$tabell.AutoSizeColumnsMode   = 'Fill'
$tabell.GridColor             = [System.Drawing.Color]::FromArgb(228, 234, 231)
$tabell.CellBorderStyle       = 'SingleHorizontal'
$tabell.EnableHeadersVisualStyles = $false
$tabell.ColumnHeadersDefaultCellStyle.BackColor = [System.Drawing.Color]::White
$tabell.ColumnHeadersDefaultCellStyle.ForeColor = [System.Drawing.Color]::FromArgb(113, 131, 125)
$tabell.ColumnHeadersDefaultCellStyle.Font = New-Object System.Drawing.Font('Segoe UI', 8.5)
$tabell.ColumnHeadersBorderStyle = 'Single'
$tabell.RowTemplate.Height    = 24
$null = $tabell.Columns.Add('bolk',   'Omraade')
$null = $tabell.Columns.Add('felt',   'Felt')
$null = $tabell.Columns.Add('verdi',  'Verdi')
$tabell.Columns['bolk'].FillWeight  = 22
$tabell.Columns['felt'].FillWeight  = 33
$tabell.Columns['verdi'].FillWeight = 45
$vindu.Controls.Add($tabell)

$script:Inventar = $null

function Vis-Inventar {
    param($Inventar)
    $tabell.Rows.Clear()
    $grabb = [System.Drawing.Color]::FromArgb(74, 90, 85)
    $rod   = [System.Drawing.Color]::FromArgb(150, 48, 46)

    foreach ($navn in $Inventar.Data.Keys) {
        $verdier = $Inventar.Data[$navn]
        if (-not $verdier) {
            $i = $tabell.Rows.Add($navn, '(ikke tilgjengelig)', 'krever rettigheter eller mangler paa denne maskinen')
            $tabell.Rows[$i].DefaultCellStyle.ForeColor = $grabb
            continue
        }
        $forste = $true
        foreach ($felt in $verdier.Keys) {
            $i = $tabell.Rows.Add($(if ($forste) { $navn } else { '' }), $felt, $verdier[$felt])
            if ($forste) {
                $tabell.Rows[$i].Cells['bolk'].Style.Font =
                    New-Object System.Drawing.Font('Segoe UI Semibold', 9)
            }
            $forste = $false
        }
    }

    foreach ($h in $Inventar.HoppetOver) {
        $i = $tabell.Rows.Add('Hoppet over', ($h -split ' - ')[0], $h)
        $tabell.Rows[$i].DefaultCellStyle.ForeColor = $rod
    }
}

$knSamle.Add_Click({
    $status.Text = 'Samler inn...'
    $vindu.Cursor = 'WaitCursor'
    $knSamle.Enabled = $false
    try {
        $script:Inventar = Get-Inventar
        Vis-Inventar $script:Inventar
        $hoppet = $script:Inventar.HoppetOver.Count
        $status.Text = if ($hoppet) {
            "Ferdig - $hoppet omraade(r) hoppet over."
        } else {
            'Ferdig - alt samlet inn.'
        }
    } finally {
        $vindu.Cursor = 'Default'
        $knSamle.Enabled = $true
    }
})

$knJson.Add_Click({
    if (-not $script:Inventar) { $status.Text = 'Samle inn foerst.'; return }
    $d = New-Object System.Windows.Forms.SaveFileDialog
    $d.Filter   = 'JSON (*.json)|*.json'
    $d.FileName = "inventar-$($env:COMPUTERNAME)-$(Get-Date -Format 'yyyyMMdd').json"
    if ($d.ShowDialog() -eq 'OK') {
        $script:Inventar | ConvertTo-Json -Depth 6 |
            Set-Content -Path $d.FileName -Encoding UTF8
        $status.Text = "Lagret $([System.IO.Path]::GetFileName($d.FileName))"
    }
})

$knHtml.Add_Click({
    if (-not $script:Inventar) { $status.Text = 'Samle inn foerst.'; return }
    $d = New-Object System.Windows.Forms.SaveFileDialog
    $d.Filter   = 'HTML (*.html)|*.html'
    $d.FileName = "inventar-$($env:COMPUTERNAME)-$(Get-Date -Format 'yyyyMMdd').html"
    if ($d.ShowDialog() -eq 'OK') {
        Ut-Html $script:Inventar | Set-Content -Path $d.FileName -Encoding UTF8
        $status.Text = 'Rapport lagret - aapner i nettleseren'
        Start-Process $d.FileName
    }
})

if ([string]::IsNullOrWhiteSpace($Endepunkt)) {
    $knSend.Enabled = $false
    $knSend.Text    = 'Send til server (av)'
    $tips           = New-Object System.Windows.Forms.ToolTip
    $tips.SetToolTip($knSend, 'Avskrudd. Start med -Endepunkt <url> for aa slaa paa. ' +
                              'Mottakssiden settes opp av Fosen IKT.')
} else {
    $knSend.Add_Click({
        if (-not $script:Inventar) { $status.Text = 'Samle inn foerst.'; return }
        $svar = [System.Windows.Forms.MessageBox]::Show(
            "Sende inventaret til:`n$Endepunkt`n`nData om denne maskinen forlater PC-en.",
            'Bekreft sending', 'OKCancel', 'Question')
        if ($svar -ne 'OK') { return }
        try {
            $status.Text = 'Sender...'
            $json = $script:Inventar | ConvertTo-Json -Depth 6 -Compress
            Invoke-RestMethod -Uri $Endepunkt -Method Post -Body $json `
                -ContentType 'application/json; charset=utf-8' -TimeoutSec 20 | Out-Null
            $status.Text = 'Sendt.'
        } catch {
            $status.Text = 'Sending feilet.'
            [System.Windows.Forms.MessageBox]::Show(
                $_.Exception.Message, 'Sending feilet', 'OK', 'Warning') | Out-Null
        }
    })
}

$vindu.Add_Shown({ $knSamle.PerformClick() })
[void]$vindu.ShowDialog()
