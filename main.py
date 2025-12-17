import cv2
import json
import numpy as np
import os
import sys

# AYARLAR
VIDEO_SOURCE = "carPark.mp4"
JSON_FILE = "park_positions.json"
FIXED_WIDTH = 1280
FIXED_HEIGHT = 720

# TABELA BOYUTLARI
HUD_W = 320
HUD_H = 550
MARGIN = 20


# DEĞİŞKENLER

park_areas = []
drawing = False
start_point = (0, 0)

def nothing(x):
    pass


# GÖRÜNTÜ İŞLEME

def preprocess_image(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (3, 3), 1)
    thresh = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY_INV, 25, 16)
    thresh = cv2.medianBlur(thresh, 5)
    kernel = np.ones((3, 3), np.uint8)
    dilated = cv2.dilate(thresh, kernel, iterations=1)
    return dilated


# MODERN TABELA ve GÖRSELLEŞTİRME ARAÇLARI


def draw_rounded_rect(img, top_left, bottom_right, color, thickness, radius=15, alpha=1.0):
    """ Yuvarlak köşeli dikdörtgen çizer """
    x1, y1 = top_left
    x2, y2 = bottom_right
    
    corners = [
        ((x1 + radius, y1 + radius), 180, 270),
        ((x2 - radius, y1 + radius), 270, 360),
        ((x2 - radius, y2 - radius), 0, 90),
        ((x1 + radius, y2 - radius), 90, 180)
    ]
    
    overlay = img.copy()
    cv2.rectangle(overlay, (x1 + radius, y1), (x2 - radius, y2), color, -1)
    cv2.rectangle(overlay, (x1, y1 + radius), (x2, y2 - radius), color, -1)
    
    for center, start_angle, end_angle in corners:
        cv2.ellipse(overlay, center, (radius, radius), 0, start_angle, end_angle, color, -1)
        
    if thickness > 0:
        cv2.line(overlay, (x1 + radius, y1), (x2 - radius, y1), color, thickness, cv2.LINE_AA)
        cv2.line(overlay, (x1 + radius, y2), (x2 - radius, y2), color, thickness, cv2.LINE_AA)
        cv2.line(overlay, (x1, y1 + radius), (x1, y2 - radius), color, thickness, cv2.LINE_AA)
        cv2.line(overlay, (x2, y1 + radius), (x2, y2 - radius), color, thickness, cv2.LINE_AA)
        for center, start_angle, end_angle in corners:
            cv2.ellipse(overlay, center, (radius, radius), 0, start_angle, end_angle, color, thickness, cv2.LINE_AA)

    cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0, img)

def draw_modern_hud(img, total_spots, empty_list):
    h, w, _ = img.shape
    
    # Konumlar
    x1 = w - HUD_W - MARGIN
    y1 = MARGIN
    x2 = w - MARGIN
    y2 = MARGIN + HUD_H
    
    # 1. ARKA PLAN daya saydam olması için
    #  Sayı küçüldükçe şeffaflık artar.
    draw_rounded_rect(img, (x1, y1), (x2, y2), (20, 20, 25), -1, radius=20, alpha=0.40)
    
    # Çerçeveyi biraz daha belirgin tuttumki sınırları belli olsun
    draw_rounded_rect(img, (x1, y1), (x2, y2), (150, 150, 150), 1, radius=20, alpha=0.60)

    #BAŞLIK
    cv2.putText(img, "OTOPARK ASISTANI", (x1 + 60, y1 + 40), cv2.FONT_HERSHEY_TRIPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA)
    cv2.line(img, (x1 + 40, y1 + 55), (x2 - 40, y1 + 55), (150, 150, 150), 1)

    #HESAPLAMALAR
    empty_count = len(empty_list)
    occupied_count = total_spots - empty_count
    ratio = occupied_count / total_spots if total_spots > 0 else 0
    percent = int(ratio * 100)
    
    # Renk Paleti (BGR)
    if empty_count == 0:
        main_color = (50, 50, 255)   # Kırmızı için
        status = "DOLU"
    elif empty_count < 5:
        main_color = (0, 165, 255)   # Turuncü için
        status = "YOGUN"
    else:
        main_color = (0, 255, 127)   # yeşil için
        status = "MUSAIT"

    # BÜYÜK RAKAM boş yer için
    center_x = x1 + HUD_W // 2
    center_y = y1 + 130
    
    text = str(empty_count)
    font_scale = 3.5
    text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_DUPLEX, font_scale, 3)[0]
    text_x = center_x - text_size[0] // 2
    
    # Yazının daha iyi okunması için hafif gölge
    cv2.putText(img, text, (text_x+2, center_y+2), cv2.FONT_HERSHEY_DUPLEX, font_scale, (0,0,0), 3, cv2.LINE_AA)
    cv2.putText(img, text, (text_x, center_y), cv2.FONT_HERSHEY_DUPLEX, font_scale, (255, 255, 255), 3, cv2.LINE_AA)
    
    cv2.putText(img, "BOS YER", (center_x - 35, center_y + 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1, cv2.LINE_AA)

    #İSTATİSTİK KUTUCUKLARI
    box_w = 100
    box_h = 40
    gap = 20
    start_box_x = x1 + (HUD_W - (2*box_w + gap)) // 2
    box_y = y1 + 200
    
    # Kutu 1: Toplam
    draw_rounded_rect(img, (start_box_x, box_y), (start_box_x + box_w, box_y + box_h), (50, 50, 50), -1, radius=10, alpha=0.6)
    cv2.putText(img, f"TOP: {total_spots}", (start_box_x + 15, box_y + 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    
    # Kutu 2: Durum
    bx2 = start_box_x + box_w + gap
    draw_rounded_rect(img, (bx2, box_y), (bx2 + box_w, box_y + box_h), main_color, -1, radius=10, alpha=0.5)
    cv2.rectangle(img, (bx2, box_y), (bx2 + box_w, box_y + box_h), main_color, 1)
    
    sts_size = cv2.getTextSize(status, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)[0]
    cv2.putText(img, status, (bx2 + (box_w - sts_size[0])//2, box_y + 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)

    #MODERN BAR
    bar_x = x1 + 25
    bar_y = y1 + 270
    bar_w = HUD_W - 50
    bar_h = 25
    
    # Bar Arka Planı şeffaflığı fazla yaptım
    draw_rounded_rect(img, (bar_x, bar_y), (bar_x + bar_w, bar_y + bar_h), (20, 20, 20), -1, radius=8, alpha=0.5)
    
    # Bar Doluluğu
    if ratio > 0:
        fill_w = int(bar_w * ratio)
        if fill_w < 12: fill_w = 12
        if fill_w > bar_w: fill_w = bar_w
        
        # Dolu kısım biraz daha parlak olması için
        draw_rounded_rect(img, (bar_x, bar_y), (bar_x + fill_w, bar_y + bar_h), main_color, -1, radius=8, alpha=0.9)
    
    #Yüzde Yazısı
    bar_text = f"%{percent} DOLULUK"
    bt_size = cv2.getTextSize(bar_text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)[0]
    bt_x = bar_x + (bar_w - bt_size[0]) // 2
    bt_y = bar_y + (bar_h + bt_size[1]) // 2 - 1
    
    cv2.putText(img, bar_text, (bt_x+1, bt_y+1), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.putText(img, bar_text, (bt_x, bt_y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)

    #LİSTE ALANI 
    cv2.putText(img, "SERBEST PARK NO", (x1 + 20, y1 + 330), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1, cv2.LINE_AA)
    
    grid_start_y = y1 + 350
    col = 0
    row = 0
    
    for p_name in empty_list[:12]:
        b_w = 80
        b_h = 30
        b_gap = 10
        bx = x1 + 25 + (col * (b_w + b_gap))
        by = grid_start_y + (row * (b_h + b_gap))
        
        # Liste kutuları (Şeffaflık ayarlı)
        cv2.rectangle(img, (bx, by), (bx + b_w, by + b_h), (0, 40, 0), -1) 
        # Şeffaflık efekti için manuel addWeighted (Basit dikdörtgenlerde)
        sub_overlay = img[by:by+b_h, bx:bx+b_w]
        rect_bg = np.full(sub_overlay.shape, (0, 40, 0), dtype=np.uint8)
        res = cv2.addWeighted(sub_overlay, 0.4, rect_bg, 0.6, 0)
        img[by:by+b_h, bx:bx+b_w] = res

        cv2.rectangle(img, (bx, by), (bx + b_w, by + b_h), (0, 255, 127), 1)
        
        nm_size = cv2.getTextSize(p_name, cv2.FONT_HERSHEY_SIMPLEX, 0.45, 1)[0]
        tx = bx + (b_w - nm_size[0]) // 2
        ty = by + (b_h + nm_size[1]) // 2 - 2
        
        cv2.putText(img, p_name, (tx, ty), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (220, 255, 220), 1, cv2.LINE_AA)
        
        col += 1
        if col > 2:
            col = 0
            row += 1


#   MOUSE EVENT
def mouse_event(event, x, y, flags, param):
    global drawing, start_point, park_areas
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        start_point = (x, y)
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        end_point = (x, y)
        w, h = end_point[0] - start_point[0], end_point[1] - start_point[1]
        if abs(w) > 10 and abs(h) > 10: 
            rx, ry = min(start_point[0], end_point[0]), min(start_point[1], end_point[1])
            park_id = f"P-{len(park_areas) + 1}"
            park_areas.append({"id": park_id, "rect": [rx, ry, abs(w), abs(h)]})
    elif event == cv2.EVENT_RBUTTONDOWN:
        for i, spot in enumerate(park_areas):
            px, py, pw, ph = spot["rect"]
            if px < x < px + pw and py < y < py + ph:
                park_areas.pop(i)
                for idx, s in enumerate(park_areas): s["id"] = f"P-{idx + 1}"
                break


#   ANA PROGRAM
if __name__ == "__main__":
    if not os.path.exists(VIDEO_SOURCE):
        print(f"HATA: '{VIDEO_SOURCE}' yok!")
    else:
        cap = cv2.VideoCapture(VIDEO_SOURCE)
        
        # 1. KURULUM
        if not os.path.exists(JSON_FILE):
            print("--- KURULUM ---")
            cv2.namedWindow("KURULUM")
            cv2.setMouseCallback("KURULUM", mouse_event)
            
            ret, frame = cap.read()
            if not ret:
                print("Video okunamadı.")
            else:
                frame = cv2.resize(frame, (FIXED_WIDTH, FIXED_HEIGHT))

                while True:
                    display_img = frame.copy()
                    x1, y1 = FIXED_WIDTH - HUD_W - MARGIN, MARGIN
                    x2, y2 = FIXED_WIDTH - MARGIN, MARGIN + HUD_H
                    
                    # Taslak
                    draw_rounded_rect(display_img, (x1, y1), (x2, y2), (50, 50, 50), 2, radius=20, alpha=0.5)
                    cv2.putText(display_img, "TABELA ALANI", (x1+80, y1+250), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,255), 1)

                    for spot in park_areas:
                        x, y, w, h = spot["rect"]
                        cv2.rectangle(display_img, (x, y), (x + w, y + h), (0, 255, 0), 2)
                        cv2.putText(display_img, spot["id"], (x, y-5), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0,255,0), 1)
                    
                    cv2.putText(display_img, f"Cizilen: {len(park_areas)}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
                    cv2.putText(display_img, "KAYDET: 'S' - CIKIS: 'ESC'", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                    
                    cv2.imshow("KURULUM", display_img)
                    k = cv2.waitKey(1)
                    if k == ord('s'):
                        with open(JSON_FILE, "w") as f: json.dump(park_areas, f)
                        cv2.destroyAllWindows()
                        break
                    if k == 27:
                        cap.release()
                        cv2.destroyAllWindows()
                        sys.exit()
        else:
            with open(JSON_FILE, "r") as f: park_areas = json.load(f)

        # 2. ANALİZ
        if park_areas: 
            print("Sistem Hazır. Hassasiyet ayarı yapabilirsin.")
            cv2.namedWindow("AKILLI OTOPARK")
            cv2.createTrackbar("Hassasiyet", "AKILLI OTOPARK", 900, 2500, nothing)
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            
            while True:
                ret, frame = cap.read()
                if not ret:
                    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue
                
                frame = cv2.resize(frame, (FIXED_WIDTH, FIXED_HEIGHT))
                processed_frame = preprocess_image(frame)
                threshold_value = cv2.getTrackbarPos("Hassasiyet", "AKILLI OTOPARK")
                if threshold_value < 100: threshold_value = 100
                
                empty_list = []
                overlay = frame.copy()

                for spot in park_areas:
                    x, y, w, h = spot["rect"]
                    pid = spot["id"]
                    spot_crop = processed_frame[y:y+h, x:x+w]
                    count = cv2.countNonZero(spot_crop)
                    
                    if count > threshold_value:
                        color = (0, 0, 255) # DOLU
                        cv2.rectangle(overlay, (x, y), (x+w, y+h), color, -1)
                    else:
                        color = (0, 255, 0) # BOŞ
                        empty_list.append(pid)
                        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
                        cv2.putText(frame, pid, (x, y+h-5), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255,255,255), 1)

                cv2.addWeighted(overlay, 0.4, frame, 0.6, 0, frame)
                
                # MODERN TABELA tabelayı güzelleştirmek
                draw_modern_hud(frame, len(park_areas), empty_list)

                cv2.imshow("AKILLI OTOPARK", frame)
                if cv2.waitKey(1) & 0xFF == ord('q'): break

            cap.release()
            cv2.destroyAllWindows()
            