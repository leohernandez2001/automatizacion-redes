import telnetlib
import time


HOST = "192.168.83.11"
PUERTO = 23
PASSWORD = "cisco"
ENABLE_PASSWORD = "cisco"

try:
    
    tn = telnetlib.Telnet(HOST, PUERTO, timeout=10)

    print("Conexión Telnet establecida correctamente")

   
    tn.read_until(b"Password:", timeout=10)
    tn.write(PASSWORD.encode("ascii") + b"\n")

    
    tn.read_until(b">", timeout=10)
    print("Autenticación realizada correctamente")

   
    tn.write(b"enable\n")
    tn.read_until(b"Password:", timeout=10)
    tn.write(ENABLE_PASSWORD.encode("ascii") + b"\n")

   
    tn.read_until(b"#", timeout=10)
    print("Acceso al modo privilegiado correctamente")

    
    tn.write(b"terminal length 0\n")
    time.sleep(1)
    tn.read_very_eager()

    
    tn.write(b"show ip interface brief\n")
    time.sleep(2)

    resultado = tn.read_very_eager().decode("ascii", errors="ignore")

    print("\nESTADO DE LAS INTERFACES DEL ROUTER 2:")
    print(resultado)

    
    tn.write(b"show running-config | section interface\n")
    time.sleep(2)

    resultado = tn.read_very_eager().decode("ascii", errors="ignore")

    print("\nCONFIGURACIÓN DE LAS INTERFACES:")
    print(resultado)

  
    tn.write(b"show ip route\n")
    time.sleep(2)

    resultado = tn.read_very_eager().decode("ascii", errors="ignore")

    print("\nTABLA DE ENRUTAMIENTO:")
    print(resultado)

    
    tn.write(b"exit\n")
    tn.close()

    print("\nConexión Telnet cerrada correctamente")

except Exception as e:
    print("Error durante la conexión:", e)