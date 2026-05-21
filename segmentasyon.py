import cv2
import matplotlib.pyplot as plt

# 1. GÖRÜNTÜYÜ YÜKLEME 
img = cv2.imread('rontgen1.jpg', 0)

if img is None:
    print("Hata: 'rontgen.jpg' (Ayak Röntgeni) bulunamadı!")
else:
    # 2. ÖN İŞLEME (Gürültü Giderme)
    denoised_img = cv2.medianBlur(img, 5)

    # 3. KONTRAST İYİLEŞTİRME (CLAHE - Bölgesel Germe)
    # Röntgenin o karanlık dokusunu aydınlatıp kemikleri belirginleştirme.
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    enhanced_img = clahe.apply(denoised_img)

    # 4. SEGMENTASYON (Klasik Röntgen Eşikleme: T=180 )
    # Işığı geçirmeyen bembeyaz kemikleri (180'den parlak olanları) izole ediyoruz.
    ret_val, segmented_img = cv2.threshold(enhanced_img, 180, 255, cv2.THRESH_BINARY)

    # 5. GÖRSELLEŞTİRME 
    plt.figure(figsize=(15, 10))

    # --- GÖRÜNTÜLER ---
    plt.subplot(2, 3, 1)
    plt.imshow(img, cmap='gray')
    plt.title('1. Orijinal Ayak Röntgeni')
    plt.axis('off')

    plt.subplot(2, 3, 2)
    plt.imshow(enhanced_img, cmap='gray')
    plt.title('2. CLAHE (Bölgesel İyileştirme)')
    plt.axis('off')

    plt.subplot(2, 3, 3)
    plt.imshow(segmented_img, cmap='gray')
    plt.title('3. Segmentasyon (Kemik İzolesi)')
    plt.axis('off')

    # --- HİSTOGRAMLAR ---
    plt.subplot(2, 3, 4)
    plt.hist(img.ravel(), 256, [0,256], color='black')
    plt.ylim(0, 3000) 
    plt.title('Orijinal Histogram')

    plt.subplot(2, 3, 5)
    plt.hist(enhanced_img.ravel(), 256, [0,256], color='blue')
    plt.ylim(0, 3000) 
    plt.title('CLAHE Histogram')

    plt.subplot(2, 3, 6)
    plt.hist(segmented_img.ravel(), 256, [0,256], color='red')
    plt.title('Segmentasyon Çıktısı (Maske)')

    plt.tight_layout()
    plt.show()