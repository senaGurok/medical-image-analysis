# Medical X-Ray Image Processing & Bone Segmentation

Bu proje, tıbbi X-Ray (röntgen) görüntüleri üzerinde teşhis netliğini artırmak ve kemik yapılarını izole etmek amacıyla geliştirilmiş bir görüntü işleme ve segmentasyon çalışmasıdır. Proje kapsamında uygulanan metodolojiler, IEEE akademik standartlarına uygun olarak raporlanmıştır.

## Kullanılan Teknolojiler ve Algoritmalar
* **Dil & Araçlar:** Python, OpenCV (`cv2`), Matplotlib, NumPy.
* **Ön İşleme (Preprocessing):** `cv2.medianBlur` kullanılarak medikal görüntülerdeki parazitlerin (noise) filtrelenmesi.
* **Kontrast Optimizasyonu:** `cv2.createCLAHE` (Contrast Limited Adaptive Histogram Equalization) algoritması ile bölgesel kontrast germe yapılarak kemik dokularının belirginleştirilmesi.
* **Segmentasyon:** Görüntü matrisleri üzerinde spesifik eşikleme (Thresholding) işlemleri uygulanarak kemik dokularının arka plandan izole edilmesi.

## Proje Çıktıları
*(<img width="1680" height="1014" alt="Figure_1" src="https://github.com/user-attachments/assets/4a2ac6d5-1880-4def-9096-ff0267cb11da" />
<img width="1680" height="1014" alt="Figure_2" src="https://github.com/user-attachments/assets/fd0c9e9c-a5cd-482a-a26e-4c39c98ac059" />
<img width="1680" height="986" alt="Figure_3" src="https://github.com/user-attachments/assets/baf26f4a-b98a-47e7-a5bf-bc2b4606fce7" />

)*

## Teknik Rapor
Projenin matematiksel altyapısını, algoritma seçimlerini ve performans analizlerini içeren detaylı akademik rapora repodaki `IEEE_XRay_Segmentation_Report.pdf` dosyasından ulaşabilirsiniz.
