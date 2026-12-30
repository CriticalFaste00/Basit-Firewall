yasakli_ipler = ["192.168.1.50", "10.0.0.5", "172.16.0.9"]

gelen_ip = input("Bağlanmak isteyen IP adresini girin: ")

if gelen_ip in yasakli_ipler:
    print("[ENGEL] Bu IP adresi kara listede! Bağlantı reddedildi.")
else:
    print("[İZİN] Güvenli IP. Sisteme bağlantıya izin verildi.")
