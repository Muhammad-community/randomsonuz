import random
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(title="Mushuklar Faktlari API")

# 1. Ma'lumotlar modeli
class Vazifa(BaseModel):
    id: int
    nomi: str
    bajarildi: bool = False

vazifalar_ro_yxati = []

# 2. Mushuklar haqidagi faktlar bazasi (namuna uchun bir nechta)
mushuk_faktlari_pool = [
    "Mushuklar o'z umrining 70% qismini uxlab o'tkazadi.",
    "Mushuklar 100 xil turli xil tovush chiqara oladi, itlar esa faqat 10 xil.",
    "Mushukning burni xuddi odam barmoq izi kabi noyobdir.",
    "Mushuklar shirinlik ta'mini sezishmaydi.",
    "Mushuklar o'z bo'yidan 6 marta balandroqqa sakray oladi.",
    "Dunyodagi eng qadimgi uy mushugi 9500 yil oldin Kiprda topilgan.",
    "Mushuklar yurganida ikkala o'ng oyoq, keyin ikkala chap oyoqlarini tashlaydi.",
    "Eshatuvchi mushuklar odatda ko'k ko'zli va oq rangda bo'ladi.",
    "Mushuklarning har bir qulog'ida 32 ta mushak bor.",
    "Mushuklar terlamaydi, faqat panjalarining pastki qismi orqali issiqlik chiqaradi."
]

@app.get("/")
def home():
    return {"xabar": "Bosh sahifa. /fact sahifasiga o'ting!"}

# --- YANGI QISM: /fact ENDPOINTI ---

@app.get("/fact")
def get_cat_facts():
    """
    Random tarzda 50 ta mushuklar haqidagi faktni qaytaradi.
    random.choices funksiyasi ro'yxatdan k=50 ta tasodifiy elementni tanlab oladi.
    """
    # random.choices ro'yxatdagi ma'lumotlarni takrorlab bo'lsa ham 50 taga yetkazib beradi
    random_50_facts = random.choices(mushuk_faktlari_pool, k=50)
    
    return {
        "miqdori": len(random_50_facts),
        "faktlar": random_50_facts
    }

# ----------------------------------

@app.post("/tasks/create")
def create_task(yangi_vazifa: Vazifa):
    vazifalar_ro_yxati.append(yangi_vazifa)
    return {"xabar": "Qo'shildi", "data": yangi_vazifa}