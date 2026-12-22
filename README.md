# Klavye Hız Grafiği (xygrafik)

PySide6 (Qt) ile yazılmış küçük bir masaüstü uygulaması: pencere açıkken basılan tuşları
sayar ve zamana karşı canlı bir X-Y grafiğine çizer.

## Ne yapar

- **Başlat / Durdur** düğmesiyle sayım başlar ve durur.
- Grafik, toplam tuş sayısını zamana göre çizer; görünen aralık açılır listeden seçilir:
  son 30 saniye, son 60 saniye ya da son 2 dakika.
- Sağ alttaki LCD gösterge, son 10 saniyedeki tuşlardan hesaplanan dakikadaki tuş
  sayısını gösterir.
- Üstte canlı tarih ve saat var. **F11** tam ekranı açıp kapatır; pencere boyutu
  değişince yerleşim kendini ayarlar.

## Dosyalar

| Dosya | Ne |
|---|---|
| `main.py` | Uygulama: canlı grafik (`LiveGraphView`, `QPainter` ile çizim) ve ana pencere |
| `xygrafik.ui` | Qt Designer ile hazırlanmış arayüz |
| `ui_xygrafik.py` | `.ui` dosyasından üretilmiş Python sınıfı |

## Çalıştırma

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install PySide6
python main.py
```

Arayüzü Qt Designer'da değiştirirseniz Python dosyasını yeniden üretin:

```bash
pyside6-uic xygrafik.ui -o ui_xygrafik.py
```
