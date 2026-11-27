import socket
from datetime import datetime
hedef = "127.0.0.1"

print("-" * 50)
print(f"Hedef Taraniyor: {hedef}")
print(f"Baslangic Zamani: {datetime.now()}")
print("-" * 50)
yaygin_portlar = [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 3306, 3389, 8080]

try:
    for port in yaygin_portlar:
        # IPv4 ve TCP bağlantısı için soket oluştur
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Her port için maksimum 0.5 saniye bekle
        socket.setdefaulttimeout(0.5)
        
        # Bağlanmayı dene (0 dönerse port açıktır)
        sonuc = s.connect_ex((hedef, port))
        if sonuc == 0:
            print(f"[+] Port {port}: ACIK")
        else:
            print(f"[-] Port {port}: Kapali")
        s.close()

except KeyboardInterrupt:
    print("\nTarama kullanici tarafindan durduruldu.")
except socket.error:
    print("\nSunucuya baglanilamadi.")

print("-" * 50)
print("Tarama tamamlandi.")