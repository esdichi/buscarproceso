import subprocess

programa = "suscribete"

resultado = subprocess.run(
    ["powershell", "-Command", f"Get-Process -Name *'{programa}'* -ErrorAction SilentlyContinue"],
    capture_output=True,
    text=True
)

if resultado.stdout.strip():
    print(f"✅ El programa '{programa}' SÍ está funcionando:")
    print(resultado.stdout)
else:
    print(f"❌ El programa '{programa}' NO está en ejecución.")
