from ultralytics import YOLO
from collections import Counter
from PIL import Image
import cv2
import numpy as np
import pandas as pd
 

MODEL = YOLO("best.pt")

CLASS_NAMES = [
    "Ayam Goreng -260 kal per 100 gr-",
    "Capcay -67 kal per 100gr-",
    "Nasi -129 kal per 100gr-",
    "Sayur bayam -36 kal per 100gr-",
    "Sayur kangkung -98 kal per 100gr-",
    "Sayur sop -22 kal per 100gr-",
    "Tahu -80 kal per 100 gr-",
    "Telur Dadar -93 kal per 100gr-",
    "Telur Mata Sapi -110kal1butir-",
    "Telur Rebus -78kal 1butir-",
    "Tempe -225 kal per 100 gr-",
    "Tumis buncis -65 kal per 100gr-",
    "food-z7P4",  # label noise, kalori 0
]
 

CALORY_MAP = {
    "Ayam Goreng -260 kal per 100 gr-":  260,
    "Capcay -67 kal per 100gr-":          67,
    "Nasi -129 kal per 100gr-":          129,
    "Sayur bayam -36 kal per 100gr-":     36,
    "Sayur kangkung -98 kal per 100gr-":  98,
    "Sayur sop -22 kal per 100gr-":       22,
    "Tahu -80 kal per 100 gr-":           80,
    "Telur Dadar -93 kal per 100gr-":     93,
    "Telur Mata Sapi -110kal1butir-":    110,
    "Telur Rebus -78kal 1butir-":         78,
    "Tempe -225 kal per 100 gr-":        225,
    "Tumis buncis -65 kal per 100gr-":    65,
    "food-z7P4":                           0,  # ignore
}
 

BOX_COLORS = [
    (0, 165, 255),   # Ayam Goreng   - orange
    (255, 200, 0),   # Capcay        - cyan muda
    (0, 200, 255),   # Nasi          - kuning
    (0, 255, 100),   # Sayur bayam   - hijau
    (0, 220, 80),    # Sayur kangkung- hijau tua
    (100, 255, 180), # Sayur sop     - mint
    (255, 100, 200), # Tahu          - pink
    (200, 80, 255),  # Telur Dadar   - ungu
    (255, 80, 180),  # Telur Mata Sapi
    (180, 80, 255),  # Telur Rebus
    (50, 180, 255),  # Tempe         - biru muda
    (80, 255, 150),  # Tumis buncis
    (180, 180, 180), # food-z7P4     - abu (noise)
]
 

def detect_calories(image: Image.Image):
    """
    Parameters
    ----------
    image : PIL.Image
 
    Returns
    -------
    annotated_image : PIL.Image   — gambar dengan bounding box
    df_result       : pd.DataFrame — tabel ringkasan per makanan
    total_calories  : int          — total kalori semua deteksi
    status_html     : str          — HTML badge status
    """
    results = MODEL.predict(source=image, save=False, conf=0.3)[0]
    image_np = np.array(image)
    annotated_img = image_np.copy()
 
    class_counter = Counter()
    calory_counter = Counter()   # total kalori per label
 
    for box in results.boxes:
        cls_id = int(box.cls)
        label  = CLASS_NAMES[cls_id]
        conf   = float(box.conf)
        x1, y1, x2, y2 = map(int, box.xyxy[0])
 
        class_counter[label]  += 1
        calory_counter[label] += CALORY_MAP.get(label, 0)
 
        # Bounding box
        color = BOX_COLORS[cls_id]
        cv2.rectangle(annotated_img, (x1, y1), (x2, y2), color, 2)
 
        # Label teks
        short_name = label.split(" -")[0]  # ambil nama makanan saja
        text = f"{short_name} [{conf:.2f}]"
        cv2.putText(
            annotated_img, text, (x1, y1 - 8),
            cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2
        )
 
    
    rows = []
    for label, count in class_counter.items():
        kal_per_item = CALORY_MAP.get(label, 0)
        total_kal    = kal_per_item * count
        short_name   = label.split(" -")[0]
        rows.append({
            "Makanan":          short_name,
            "Jumlah":           count,
            "Kalori/Item (kal)": kal_per_item,
            "Total Kalori (kal)": total_kal,
        })
 
    df_result = pd.DataFrame(rows) if rows else pd.DataFrame(
        columns=["Makanan", "Jumlah", "Kalori/Item (kal)", "Total Kalori (kal)"]
    )
 
    total_calories = df_result["Total Kalori (kal)"].sum() if not df_result.empty else 0
 
    
    if df_result.empty:
        status_html = (
            "<div style='padding:10px; background-color:#f5f5f5; color:#555;"
            "border-left:6px solid #aaa; font-weight:bold;'>"
            "⚠️ Tidak ada makanan terdeteksi.</div>"
        )
    else:
        status_html = (
            f"<div style='padding:10px; background-color:#fff8e1; color:#7a4f00;"
            f"border-left:6px solid #f5a623; font-weight:bold;'>"
            f"✅ {len(class_counter)} jenis makanan terdeteksi — "
            f"Total: <span style='font-size:1.2em'>{int(total_calories)} kal</span></div>"
        )
 
    return Image.fromarray(annotated_img), df_result, int(total_calories), status_html
