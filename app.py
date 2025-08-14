import streamlit as st
import pandas as pd
from datetime import datetime

# Oturum durumu başlatma
if 'rows' not in st.session_state:
    st.session_state.rows = []

# Başlık
st.title("THY Hisse Getiri Hesaplama")

# Güncel tarih ve fiyat girişi
col1, col2 = st.columns(2)
with col1:
    calc_date = st.date_input("Hesaplama Tarihi", datetime(2025, 8, 9))
with col2:
    current_price = st.number_input("Güncel THY Fiyatı", value=314.25, step=0.01)

# Tablo başlıkları
st.subheader("Hisse Alım Bilgileri")
headers = st.columns(8)
headers[0].write("**Sil**")
headers[1].write("**KOD**")
headers[2].write("**FİYAT**")
headers[3].write("**ALIŞ TARİHİ**")
headers[4].write("**GEÇEN GÜN**")
headers[5].write("**KAZANÇ %**")
headers[6].write("**YILLIK ORT. %**")
headers[7].write("**DÜZENLE**")

# Satırları işleme
to_delete = []
for i, row in enumerate(st.session_state.rows):
    cols = st.columns(8)
    
    # Silme butonu
    with cols[0]:
        if st.button("🗑️", key=f"del_{i}"):
            to_delete.append(i)
    
    # Giriş alanları
    with cols[1]:
        code = st.text_input("KOD", value=row['code'], key=f"code_{i}", label_visibility="collapsed")
    with cols[2]:
        price = st.number_input("FİYAT", value=row['price'], key=f"price_{i}", step=0.01, label_visibility="collapsed")
    with cols[3]:
        buy_date = st.date_input("ALIŞ TARİHİ", value=row['buy_date'], key=f"date_{i}", label_visibility="collapsed")
    
    # Hesaplamalar
    days_passed = (calc_date - buy_date).days
    gain_pct = ((current_price - price) / price) * 100 if price else 0
    annual_gain = gain_pct * (365 / days_passed) if days_passed > 0 else 0
    
    # Sonuçlar
    with cols[4]:
        st.write(f"{days_passed}")
    with cols[5]:
        st.write(f"{gain_pct:.2f}")
    with cols[6]:
        st.write(f"{annual_gain:.2f}" if days_passed > 0 else "-")
    
    # Güncelleme butonu
    with cols[7]:
        if st.button("↻", key=f"upd_{i}"):
            st.session_state.rows[i] = {
                'code': code,
                'price': price,
                'buy_date': buy_date
            }

# İşaretlenen satırları sil
for i in sorted(to_delete, reverse=True):
    del st.session_state.rows[i]

# Yeni satır ekleme
if st.button("➕ Yeni Hisse Ekle"):
    st.session_state.rows.append({
        'code': "THY",
        'price': 300.00,
        'buy_date': datetime.now().date()
    })

# Örnek veri yükleme
if st.button("Örnek Veri Yükle"):
    st.session_state.rows = [
        {'code': 'THY4', 'price': 13.29, 'buy_date': datetime(2020, 2, 24).date()},
        {'code': 'THY7', 'price': 12.27, 'buy_date': datetime(2020, 6, 1).date()},
        {'code': 'THY8', 'price': 12.06, 'buy_date': datetime(2020, 7, 15).date()},
        {'code': 'THY9', 'price': 25.50, 'buy_date': datetime(2022, 2, 24).date()},
        {'code': 'THY10', 'price': 28.82, 'buy_date': datetime(2022, 3, 28).date()},
        {'code': 'THY11', 'price': 138.25, 'buy_date': datetime(2022, 12, 28).date()},
        {'code': 'THY12', 'price': 145.20, 'buy_date': datetime(2023, 1, 5).date()},
        {'code': 'THY13', 'price': 218.00, 'buy_date': datetime(2023, 9, 18).date()},
        {'code': 'THY14', 'price': 289.00, 'buy_date': datetime(2024, 8, 7).date()},
        {'code': 'THY15', 'price': 267.10, 'buy_date': datetime(2024, 10, 9).date()},
        {'code': 'THY16', 'price': 289.25, 'buy_date': datetime(2025, 3, 21).date()},
        {'code': 'THY17', 'price': 292.50, 'buy_date': datetime(2025, 4, 30).date()},
    ]

# Çalıştırmak için:
# streamlit run app.py