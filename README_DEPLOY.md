# THY Hisse Getiri Hesaplama — Yayına Alma (Streamlit Cloud)

Bu repoyu Streamlit Community Cloud üzerinde 5–6 dakikada canlıya alabilirsin.

## 0) Gerekli dosyalar
- `app.py` (uygulama kodun)
- `requirements.txt` (bağımlılıklar)

## 1) GitHub repo oluştur
1. GitHub hesabına giriş yap.
2. **New repository** > Örn: `thy-getiri-app`
3. Public bırak, **Create repository**.
4. **Add file > Upload files** ile `app.py` ve `requirements.txt` dosyalarını yükle, **Commit changes**.

## 2) Streamlit Cloud’a dağıt
1. https://streamlit.io/cloud adresine git ve **Sign in with GitHub** ile bağlan.
2. **New app** > GitHub repo’nu seç.
3. Branch: `main` (veya kullandığın branch)
4. **App file path**: `app.py`
5. **Deploy**

İlk kurulumdan sonra uygulaman bir URL’de (örn. `https://<senin-uygulaman>.streamlit.app`) yayınlanır. Linki iOS/Android/PC fark etmeksizin herkes tarayıcıda açabilir.

## 3) Yerelde çalıştırma (opsiyonel)
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Notlar
- `requirements.txt` sürümleri geniş tanımlı tutuldu (>=). İstersen sabitleyebilirsin.
- Uygulama dosya yapın basit: tek dosya `app.py`. Alt klasördeyse, “App file path”i buna göre gir.
