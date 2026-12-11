# Grava a tela em segundo plano (1 quadro/s) enquanto o projetista demonstra. Uso: powershell -File gravar-tela.ps1 -Saida <pasta> -Segundos 240
param([string]$Saida, [int]$Segundos = 240)
Remove-Item $Saida -Recurse -Force -ErrorAction SilentlyContinue; New-Item -ItemType Directory $Saida | Out-Null
Add-Type -AssemblyName System.Windows.Forms,System.Drawing
Add-Type 'using System.Runtime.InteropServices; public class D{[DllImport("user32.dll")] public static extern bool SetProcessDPIAware();}'; [D]::SetProcessDPIAware() | Out-Null
$b=[System.Windows.Forms.Screen]::PrimaryScreen.Bounds
for($i=0;$i -lt $Segundos;$i++){ $bmp=New-Object Drawing.Bitmap $b.Width,$b.Height; $g=[Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen($b.Location,[Drawing.Point]::Empty,$b.Size); $s=New-Object Drawing.Bitmap $bmp,($b.Width/2),($b.Height/2); $s.Save(("$Saida\f{0:D3}.jpg" -f $i),[Drawing.Imaging.ImageFormat]::Jpeg); $g.Dispose();$bmp.Dispose();$s.Dispose(); Start-Sleep -Milliseconds 1000 }
