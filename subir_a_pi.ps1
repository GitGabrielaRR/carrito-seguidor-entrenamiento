# Sube a la Raspberry Pi el conductor entrenado la noche del 30/11 -> 01/12/2026.
#   powershell -ExecutionPolicy Bypass -File .\subir_a_pi.ps1
# 1) respalda en la Pi los archivos actuales (*_antes_01dic.py)
# 2) copia los nuevos, los compila y compara md5 con los de la laptop
# 3) si la interfaz NO esta abierta, pone en el ESP32 la reversa lenta del verde a PWM 100 (rl=100)
#    (abrir el puerto reinicia el ESP32: el carro debe estar quieto)
# Despues: cerrar y volver a abrir interfaz_carro.py para que cargue el codigo nuevo.
$ErrorActionPreference = "Continue"
Set-Location $PSScriptRoot
$archivos = @("conductor_predictivo.py", "pi_conducir.py", "config_carro.py", "sim_realista.py", "optimizar_realista.py", "aplicar_rl100.sh")

$pi = $null
foreach ($h in @("raspberry8.local", "172.20.10.2")) {
    ssh -o BatchMode=yes -o ConnectTimeout=6 "raspberry8@$h" "true" 2>$null
    if ($LASTEXITCODE -eq 0) { $pi = "raspberry8@$h"; break }
}
if ($null -eq $pi) { Write-Host "No encuentro la Pi (raspberry8.local ni 172.20.10.2). Esta encendida y en el hotspot?"; exit 1 }
Write-Host "Pi encontrada: $pi"

$lista = $archivos -join " "
ssh $pi "cd ~/carrito && for f in $lista; do [ -f `$f ] && cp -n `$f `${f%.py}_antes_01dic.py; done; echo respaldos listos"
foreach ($f in $archivos) { scp -q $f "${pi}:carrito/$f" }
ssh $pi "cd ~/carrito && python3 -m py_compile $($archivos[0..4] -join ' ') && echo compila"

$mal = 0
foreach ($f in $archivos) {
    $local = (Get-FileHash $f -Algorithm MD5).Hash.ToLower()
    $remoto = (ssh $pi "md5sum ~/carrito/$f").Split(" ")[0]
    if ($local -eq $remoto) { Write-Host "  OK  $f" } else { Write-Host "  DISTINTO  $f"; $mal++ }
}
if ($mal -gt 0) { Write-Host "Hay archivos que no quedaron iguales: no usar todavia."; exit 1 }

$gui = ssh $pi "pgrep -f '[i]nterfaz_carro.py' || true"
if ($gui) {
    Write-Host "La interfaz esta abierta: NO toque el ESP32. Cierrala con el carro quieto y vuelve a correr este script para poner rl=100."
} else {
    ssh $pi "sh ~/carrito/aplicar_rl100.sh"
    Write-Host "Ajuste rl=100 enviado al ESP32 (revisa arriba que diga rl,100)."
}
Write-Host "Listo. Abre interfaz_carro.py en la Pi para usar el conductor nuevo."

