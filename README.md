# AuraMatch

**Sadece işinizi değil, auranızı da match'liyorsunuz.**

Çok ajanlı RAG tabanlı aday–ilan eşleştirme uygulaması.

## Özellikler

- **Bulut mod:** Gemini ile derin analiz (GOOGLE_API_KEY gerekir)
- **Çevrimdışı mod:** İnternet/API olmadan yerel embedding (Chroma + MiniLM) ve kural tabanlı skorlama
- PDF yükleme, vektör indeksleme, skor ve mülakat sorusu üretimi

## Kurulum

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

`.env` örneği:

```env
GOOGLE_API_KEY=your_key_here
GEMINI_MODEL=gemini-2.0-flash
# FORCE_OFFLINE=true     # sadece API kullanmayacaksanız açın
LOG_LEVEL=INFO
```

`GOOGLE_API_KEY` tanımlıysa eşleştirme ve **mülakat soruları** Gemini ile üretilir. `FORCE_OFFLINE=true` ise şablon sorulara düşer.

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

İsteğe bağlı: `frontend/.env`

```env
VITE_API_URL=http://127.0.0.1:8000
```

## Sorun giderme

**PDF yüklerken 500 / “dimension 3072 vs 384”:** Daha önce Gemini ile indekslenmiş Chroma verisi, çevrimdışı moddaki yerel embedding ile uyuşmuyor. Backend yeniden başlayınca koleksiyonlar otomatik sıfırlanır; gerekirse `backend/database` klasörünü silip backend’i tekrar çalıştırın.

## Çevrimdışı kullanım

1. Backend’i yerelde çalıştırın (`uvicorn`).
2. `GOOGLE_API_KEY` tanımlamayın veya `FORCE_OFFLINE=true` kullanın.
3. İlk çalıştırmada yerel embedding modeli indirilebilir; sonrasında ağ olmadan devam eder.
4. Üretim build’inde (`npm run build`) service worker arayüz kabuğunu önbelleğe alır; analiz yine yerel API üzerinden yapılır.

## API

| Endpoint | Açıklama |
|----------|----------|
| `GET /health` | Durum ve `analysis_mode` (`cloud` / `offline`) |
| `POST /upload/cv` | CV PDF |
| `POST /upload/job` | İlan PDF |
| `POST /analyze/match` | Eşleştirme raporu |