class Hasta:
    # 1. Kalıbı Çıkarma (Yapıcı Metot)
    def __init__(self, isim, yas, boy, kilo, sikayet):
        self.isim = isim
        self.yas = yas
        self.boy = boy
        self.kilo = kilo
        self.sikayet = sikayet

    # 2. Yetenek (Metot) Ekleme
    def vki_hesapla(self):
        vki = self.kilo / (self.boy ** 2)
        return round(vki, 2)

    def bilgileri_goster(self):
        print(f"--- Hasta Profili ---")
        print(f"İsim: {self.isim} | Yaş: {self.yas}")
        print(f"Şikayet: {self.sikayet}")
        print(f"Vücut Kitle İndeksi: {self.vki_hesapla()}")
        print("---------------------")

# 3. Şablonu Hayata Geçirme (Sınıfın dışı, satır başına yaslı)
hasta1 = Hasta("Uğur Duman", 23, 1.93, 112.0, "Rutin Check-up ve Fiziksel Kondisyon Analizi")
hasta1.bilgileri_goster()