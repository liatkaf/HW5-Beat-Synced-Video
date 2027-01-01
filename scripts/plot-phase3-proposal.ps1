# Draw the proposed frame timeline; reads existing timing data, no video rendering.
$ErrorActionPreference='Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
Add-Type -AssemblyName System.Drawing
$p=Get-Content -Raw -Encoding UTF8 timeline-proposal.json|ConvertFrom-Json
$b=Get-Content -Raw -Encoding UTF8 beats.json|ConvertFrom-Json
$d=Get-Content -Raw -Encoding UTF8 artifacts/beat-analysis.json|ConvertFrom-Json
$bmp=New-Object Drawing.Bitmap(1600,680)
$g=[Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.TextRenderingHint=[Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$navy=[Drawing.ColorTranslator]::FromHtml('#20283E');$cream=[Drawing.ColorTranslator]::FromHtml('#E5DAC9');$amber=[Drawing.ColorTranslator]::FromHtml('#E4AE62');$purple=[Drawing.ColorTranslator]::FromHtml('#8274B8');$red=[Drawing.ColorTranslator]::FromHtml('#DD6268');$white=[Drawing.Color]::White
function Text($s,$x,$y,$size,$color,$bold=$false){$style=if($bold){[Drawing.FontStyle]::Bold}else{[Drawing.FontStyle]::Regular};$font=New-Object Drawing.Font('Segoe UI',[float]$size,$style,[Drawing.GraphicsUnit]::Pixel);$brush=New-Object Drawing.SolidBrush($color);try{$g.DrawString([string]$s,$font,$brush,[float]$x,[float]$y)}finally{$font.Dispose();$brush.Dispose()}}
function Rect($x,$y,$w,$h,$c){$br=New-Object Drawing.SolidBrush($c);try{$g.FillRectangle($br,[float]$x,[float]$y,[float]$w,[float]$h)}finally{$br.Dispose()}}
function X([double]$t){return 80+($t/($p.frame_count/$p.fps))*1440}
try{
 $g.Clear([Drawing.ColorTranslator]::FromHtml('#F6F1E9'))
 Text 'JUST ONE MORE PROMPT | proposed editing timeline' 45 25 32 $navy $true
 Text '42.421 s audio | 30 fps | 1273 frames | lyric/section timing provisional' 45 69 23 $navy
 Text 'Narrative sections (proposal only)' 45 124 22 $navy $true
 $sections=@(@{name='VERSE';start=0;end=$p.slots[4].end;col=$amber},@{name='CHORUS';start=$p.slots[5].start;end=$p.slots[13].end;col=$purple},@{name='OUTRO';start=$p.slots[14].start;end=$p.slots[15].end;col=$cream})
 foreach($s in $sections){$x1=X $s.start;$x2=X $s.end;Rect $x1 161 ($x2-$x1-2) 48 $s.col;Text $s.name ($x1+8) 169 22 $navy $true}
 Text '16 planned shots | absolute frame boundaries' 45 224 22 $navy $true
 foreach($s in $p.slots){$x1=X $s.start;$x2=X $s.end;$c=if($s.section_proposed -eq 'Verse'){$amber}elseif($s.section_proposed -eq 'Chorus'){$purple}else{$cream};Rect $x1 260 ($x2-$x1-2) 80 $c;$size=if($x2-$x1 -lt 45){12}else{19};Text $s.scene_id ($x1+3) 269 $size $navy $true;Text ('L'+$s.lyric_line) ($x1+3) 296 $(if($size -eq 12){12}else{17}) $navy}
 Text 'Supported beats (navy) and unsupported review positions (red)' 45 355 22 $navy $true
 Rect 80 396 1440 36 $white
 foreach($t in $b.beats){Rect (X $t) 399 2 30 $navy}
 foreach($t in @($d.unsupported_interior_grid_seconds)+@($d.unsupported_boundary_grid_seconds)){Rect (X $t) 395 3 37 $red}
 for($t=0;$t -le 40;$t+=5){Text ('{0}s' -f $t) ((X $t)-5) 441 18 $navy}
 Text 'Title' 45 490 19 $navy $true; Rect (X ($p.title.entrance_start_frame/$p.fps)) 492 ((X ($p.title.exit_end_frame/$p.fps))-(X ($p.title.entrance_start_frame/$p.fps))) 22 $amber
 Text 'Transition' 45 526 19 $navy $true;Rect ((X ($p.transition.center_frame/$p.fps))-4) 528 8 24 $red
 Text 'Token meter: 5 blocks, fictional depletion and final symbolic refill' 45 567 19 $navy
 Text ('QA: 15 interior cuts | max {0:F2} ms / {1:F2} frame | duration difference {2:F2} ms | zero unsupported cuts' -f $p.validation.max_cut_error_ms,$p.validation.max_cut_error_frames,$p.validation.duration_difference_ms) 45 606 22 $navy $true
 Text 'Approval pending. Planned clips are not acquired. No sung lyric/section times are confirmed.' 45 639 18 $navy
 $bmp.Save((Join-Path (Get-Location) 'artifacts/phase3-planning/timeline-proposal.png'),[Drawing.Imaging.ImageFormat]::Png)
} finally {$g.Dispose();$bmp.Dispose()}
