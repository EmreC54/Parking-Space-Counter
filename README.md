\# 🚗 Parking Space Counter / Otopark Boş Yer Sayacı



!\[Python](https://img.shields.io/badge/Python-3.x-blue) !\[OpenCV](https://img.shields.io/badge/Library-OpenCV-green)



\[🇺🇸 English](#english) | \[🇹🇷 Türkçe](#türkçe)



---



<a name="english"></a>

\## 🇺🇸 English



\### Description

This project is an \*\*Image Processing\*\* based parking space counter and assistant system developed using Python and OpenCV. It analyzes a video feed from a parking lot to detect available parking spots in real-time and displays the information on a modern User Interface (HUD).



\### 🎯 Features

\* \*\*Park Position Selection:\*\* Manually select parking spots using the mouse.

\* \*\*Real-time Analysis:\*\* Detects occupied and empty spots instantly.

\* \*\*Modern HUD:\*\* Custom-designed transparent dashboard displaying:

&nbsp;   \* Total \& Occupied spot counts.

&nbsp;   \* Dynamic Occupancy Bar (Progress Bar).

&nbsp;   \* List of available parking spot IDs.

\* \*\*Sensitivity Control:\*\* Adjustable threshold slider for different lighting conditions.



\### ⚙️ How It Works?

1\.  \*\*Preprocessing:\*\* The video frame is converted to grayscale and blurred (Gaussian Blur) to reduce noise.

2\.  \*\*Thresholding:\*\* Adaptive Thresholding is applied to convert the image into binary (black and white).

3\.  \*\*Pixel Counting:\*\* The system counts the number of non-zero (white) pixels within each defined parking box.

4\.  \*\*Decision Making:\*\*

&nbsp;   \* If white pixels > Threshold -> \*\*Occupied (Red)\*\*

&nbsp;   \* If white pixels < Threshold -> \*\*Empty (Green)\*\*



\### 🚀 Installation \& Usage

1\.  Clone the repo:

&nbsp;   ```bash

&nbsp;   git clone \[https://github.com/EmreC54/Parking-Space-Counter.git](https://github.com/EmreC54/Parking-Space-Counter.git)

&nbsp;   cd Parking-Space-Counter

&nbsp;   ```

2\.  Install dependencies:

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```

3\.  Run the code:

&nbsp;   ```bash

&nbsp;   python main.py

&nbsp;   ```

4\.  \*\*Setup:\*\* On the first run, draw rectangles around parking spots using your mouse. Press `s` to save.

5\.  \*\*Operation:\*\* Adjust the "Hassasiyet" (Sensitivity) trackbar if needed (Ideal range: ~700-710).



---



<a name="türkçe"></a>

\## 🇹🇷 Türkçe



\### Proje Hakkında

Bu proje, Python ve OpenCV kullanılarak geliştirilmiş, görüntü işleme tabanlı bir otopark boş yer tespit sistemidir. Otopark kamera görüntüsünü analiz ederek gerçek zamanlı doluluk oranını hesaplar ve modern bir arayüz üzerinde kullanıcıya sunar.



\### 🎯 Özellikler

\* \*\*Park Yeri Seçimi:\*\* Mouse ile park yerlerini manuel olarak çizip kaydetme.

\* \*\*Gerçek Zamanlı Analiz:\*\* Dolu ve boş yerlerin anlık tespiti.

\* \*\*Modern Gösterge Paneli (HUD):\*\* Özel tasarım şeffaf panel üzerinde:

&nbsp;   \* Toplam ve Dolu araç sayısı.

&nbsp;   \* Dinamik Doluluk Çubuğu (Yüzdeli Bar).

&nbsp;   \* Boş olan park yerlerinin numaraları.

\* \*\*Hassasiyet Ayarı:\*\* Işık değişimlerine karşı ayarlanabilir eşik değeri çubuğu.



\### ⚙️ Nasıl Çalışır?

1\.  \*\*Ön İşleme:\*\* Görüntü gri tona çevrilir ve gürültüyü azaltmak için bulanıklaştırılır (Gaussian Blur).

2\.  \*\*Eşikleme:\*\* Adaptive Threshold uygulanarak görüntü siyah-beyaza (binary) dönüştürülür. Arabaların kenarları ve detayları beyaz piksel olarak ortaya çıkar.

3\.  \*\*Piksel Sayma:\*\* Belirlenen her bir park karesinin içindeki beyaz pikseller sayılır (`cv2.countNonZero`).

4\.  \*\*Karar Mekanizması:\*\*

&nbsp;   \* Beyaz piksel sayısı > Eşik Değeri (Threshold) ise -> \*\*DOLU (Kırmızı)\*\*

&nbsp;   \* Beyaz piksel sayısı < Eşik Değeri ise -> \*\*BOŞ (Yeşil)\*\*



\### 🚀 Kurulum ve Kullanım

1\.  Projeyi indirin:

&nbsp;   ```bash

&nbsp;   git clone \[https://github.com/EmreC54/Parking-Space-Counter.git](https://github.com/EmreC54/Parking-Space-Counter.git)

&nbsp;   cd Parking-Space-Counter

&nbsp;   ```

2\.  Gerekli kütüphaneleri kurun:

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```

3\.  Projeyi çalıştırın:

&nbsp;   ```bash

&nbsp;   python main.py

&nbsp;   ```

4\.  \*\*Kurulum:\*\* İlk açılışta park yerlerini mouse ile kare içine alın. Kaydetmek için `s` tuşuna basın.

5\.  \*\*Kullanım:\*\* "Hassasiyet" çubuğunu kullanarak algılama hassasiyetini ayarlayabilirsiniz (İdeal aralık: ~700-710).



---

