# Örnek test verileri (fake CV & ilan)

AuraMatch’te deneme yapmak için üretilmiş **kurgusal** aday ve ilan PDF’leri.

## CV’ler (`cv/`)

| Dosya | Profil |
|--------|--------|
| `cv-ayse-yilmaz-senior-backend.pdf` | Senior Backend — Python, FastAPI, K8s |
| `cv-zeynep-demir-ai-engineer.pdf` | AI/ML — RAG, LangChain, ChromaDB |
| `cv-mert-kaya-junior-frontend.pdf` | Junior Frontend — React, TS |
| `cv-can-ozturk-devops.pdf` | DevOps — Terraform, AWS, K8s |

## İş ilanları (`job/`)

| Dosya | Pozisyon |
|--------|-----------|
| `ilan-senior-backend-fastapi.pdf` | Senior Backend @ NovaPay |
| `ilan-junior-ai-engineer.pdf` | Junior AI Engineer @ CogniHire |
| `ilan-frontend-react-mid.pdf` | Mid React Developer @ ShopVerse |
| `ilan-devops-kubernetes.pdf` | DevOps @ CloudScale |

## Önerilen eşleştirmeler (test)

| CV | İlan | Beklenen |
|----|------|----------|
| Ayşe Yılmaz | Senior Backend FastAPI | Yüksek uyum |
| Zeynep Demir | Junior AI Engineer | Yüksek uyum |
| Mert Kaya | Frontend React | Yüksek uyum |
| Can Öztürk | DevOps Kubernetes | Yüksek uyum |
| Mert Kaya | Junior AI Engineer | Düşük uyum (karşılaştırma) |
| Ayşe Yılmaz | Frontend React | Düşük uyum |

## Yeniden üretmek

```bash
cd samples
python3 generate_samples.py
```

(Gereksinim: `pymupdf` — backend `requirements.txt` ile yüklü.)