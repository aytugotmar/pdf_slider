# PDF Slider - El Hareketi Kontrol Sistemi

Bu proje, kamera ile el hareketlerini algılayarak PDF veya herhangi bir içeriği kontrol etmenizi sağlar.

## Özellikler

- � **Tek Parmak ile Kontrol**: Sadece işaret parmağınızı kullanın
  - Yukarı hareket → Scroll yukarı
  - Aşağı hareket → Scroll aşağı
  - Sağa hızlı hareket → Sonraki sayfa (sağ ok)
  - Sola hızlı hareket → Önceki sayfa (sol ok)

- 🎯 **Hassas ve Stabil**: Optimize edilmiş hareket algılama
- 📹 **Küçük Kamera Önizleme**: Ekranın sağ üstünde küçük kamera penceresi
- 🚀 **Düşük Gecikme**: Anında tepki veren kontroller
- 🎨 **Görsel Geri Bildirim**: El takibi ve hareket göstergeleri

## Kurulum

### Yöntem 1: Conda ile (Önerilen)

#### İlk Kurulum (Sıfırdan)

1. Proje klasöründe conda sanal ortamı oluşturun:

```bash
conda create --prefix ./env python=3.11 -y
```

2. Paketleri yükleyin:

```bash
conda run -p ./env pip install -r requirements.txt
```

#### Hazır Ortamı Kullanma (environment.yml ile)

Projeyi başka bir bilgisayara klonladıysanız veya ortamı yeniden oluşturmak istiyorsanız:

```bash
conda env create -p ./env -f environment.yml
```

Bu komut, `environment.yml` dosyasındaki tüm paketleri ve versiyonları otomatik olarak yükler.

### Yöntem 2: pip ile

```bash
pip install -r requirements.txt
```

## Kullanım

### Conda ile:

```bash
conda run -p ./env python gesture_controller.py
```

### Normal Python ile:

```bash
python gesture_controller.py
```

### Kontroller

**Önemli:** Sadece işaret parmağınızı kaldırın, diğer parmaklar kapalı olmalı! 👆
ekranın sağ üstünde küçük kamera penceresi açılır) 2. Elinizi kamera önüne getirin 3. **Sadece işaret parmağınızı** kaldırın (diğer parmaklar yumruk pozisyonunda) 4. Hareket ettirin:

- **⬆️ Yukarı** → Scroll Up (sayfa yukarı kaydırma)
- **⬇️ Aşağı** → Scroll Down (sayfa aşağı kaydırma)
- **➡️ Sağa hızlı** → Sonraki Sayfa (sağ ok tuşu)
- **⬅️ Sola hızlı** → Önceki Sayfa (sol ok tuşu)

5. Çıkmak için `q` tuşu veya hızlı\*\* → Önceki Sayfa (sol ok tuşu)
6. Çıkmak için `Ctrl+C`

## Gereksinimler

- Python 3.8+
- Webcam
- OpenCV
- MediaPipe
- PyAutoGUI

## Notlar

### İpuçları ve En İyi Kullanım

- 💡 **Parmak Pozisyonu**: Sadece işaret parmağınızı düz tutun, diğer parmaklar yumrukta
- 🔆 **Aydınlatma**: İyi aydınlatma kritik, ışık kaynağı arkanızda olsun
- 📏 **Mesafe**: Kameradan 40-70cm uzaklıkta optimal çalışır
- 🎯 **Hassasiyet**: Net görünüm için elinizi kameranın merkezinde tutun
- ⚡ **Scroll**: Yavaş ve düzenli yukarı/aşağı hareketler
- 🚀 **Sayfa Geçiş**: Hızlı ve belirgin sağa/sola hareketler
- � **Kamera Penceresi**: Ekranın sağ üstünde küçük önizleme görürsünüz
- 🎨 **Görsel İpuçları**:
  - Yeşil iskelet: El algılandı
  - Sarı nokta: İşaret parmağı aktif
  - "ACTIVE": Kontrol hazır
  - "Waiting...": Yanlış parmak pozisyonu
  - "No Hand": El algılanmadı
