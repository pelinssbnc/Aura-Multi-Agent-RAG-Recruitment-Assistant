#!/usr/bin/env python3
"""Örnek CV ve iş ilanı PDF'leri üretir (AuraMatch test verisi)."""

from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent
CV_DIR = ROOT / "cv"
JOB_DIR = ROOT / "job"


def write_pdf(path: Path, title: str, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = fitz.open()
    page = doc.new_page(width=595, height=842)  # A4

    y = 56
    page.insert_text((48, y), title, fontsize=16, fontname="helv", color=(0.1, 0.1, 0.2))
    y += 28
    page.draw_line((48, y), (547, y), color=(0.4, 0.4, 0.5), width=0.5)
    y += 22

    for paragraph in body.strip().split("\n\n"):
        for line in paragraph.split("\n"):
            if y > 780:
                page = doc.new_page(width=595, height=842)
                y = 56
            page.insert_text((48, y), line, fontsize=10, fontname="helv", color=(0.15, 0.15, 0.2))
            y += 14
        y += 8

    doc.save(path)
    doc.close()
    print(f"  -> {path.relative_to(ROOT.parent)}")


CVS = {
    "cv-ayse-yilmaz-senior-backend.pdf": (
        "AYŞE YILMAZ — Senior Backend Engineer",
        """
İletişim: ayse.yilmaz@ornek.com | İstanbul | LinkedIn: /in-ayseyilmaz

ÖZET
8+ yıl Python ve dağıtık sistem deneyimi. FastAPI, PostgreSQL, Docker/Kubernetes,
event-driven mimariler. Fintech ve SaaS projelerinde ekip liderliği.

TEKNİK BECERİLER
Python, FastAPI, Django, REST, GraphQL, PostgreSQL, Redis, Kafka, Docker,
Kubernetes, AWS (ECS, RDS, S3), CI/CD (GitHub Actions), pytest, microservices

İŞ DENEYİMİ
Kıdemli Backend Mühendisi — PayFlow Teknoloji (2021–Günümüz)
• Ödeme orkestrasyon servisini FastAPI ile yeniden yazdı; gecikme %40 azaldı.
• Kubernetes üzerinde 12 mikroservis, günlük 2M+ işlem.
• Teknik mülakat ve onboarding süreçlerine liderlik.

Backend Mühendisi — DataRing A.Ş. (2018–2021)
• Raporlama API’leri, Celery worker’lar, PostgreSQL optimizasyonu.

EĞİTİM
İTÜ — Bilgisayar Mühendisliği, Lisans (2014–2018)

SERTİFİKALAR
AWS Solutions Architect Associate

DİL
Türkçe (ana dil), İngilizce (C1)
""",
    ),
    "cv-mert-kaya-junior-frontend.pdf": (
        "MERT KAYA — Junior Frontend Developer",
        """
İletişim: mert.kaya@ornek.com | Ankara | GitHub: mertkaya-dev

ÖZET
1,5 yıl React deneyimi. Üniversite sonrası startup ve ajans projeleri.
UI/UX odaklı, component kütüphanesi geliştirme.

TEKNİK BECERİLER
JavaScript, TypeScript, React, Vite, HTML/CSS, Tailwind, Figma, Git

İŞ DENEYİMİ
Frontend Geliştirici (Staj + Junior) — PixelMint Studio (2023–Günümüz)
• E-ticaret vitrinleri, admin panelleri, REST entegrasyonları.

Stajyer — UniLab (2022)
• React öğrenme projeleri, unit test (Jest).

EĞİTİM
Hacettepe Üniversitesi — Bilgisayar Mühendisliği (2020–2024)

PROJELER
• TaskFlow — Kanban board (React + localStorage)
• WeatherNow — OpenWeather API istemcisi

DİL
Türkçe, İngilizce (B2)
""",
    ),
    "cv-zeynep-demir-ai-engineer.pdf": (
        "ZEYNEP DEMİR — AI / ML Engineer",
        """
İletişim: zeynep.demir@ornek.com | İzmir | Kaggle: zeynepd

ÖZET
NLP, RAG ve LLM uygulamaları. LangChain, ChromaDB, Gemini/OpenAI entegrasyonları.
Üretimde retrieval pipeline ve değerlendirme metrikleri.

TEKNİK BECERİLER
Python, PyTorch, scikit-learn, LangChain, RAG, vector databases (ChromaDB, Pinecone),
FastAPI, Docker, Git, pandas, numpy, SQL

İŞ DENEYİMİ
AI Engineer — CogniHire (2022–Günümüz)
• İK chatbot ve aday–ilan eşleştirme POC; embedding + rerank pipeline.
• Hallucination kontrolü ve golden set ile regresyon testleri.

ML Stajyer — TechNova (2021)
• Metin sınıflandırma, Türkçe BERT fine-tuning.

EĞİTİM
Ege Üniversitesi — Yapay Zeka ve Veri Bilimi Yüksek Lisans (2020–2022)
ODTÜ — Bilgisayar Mühendisliği Lisans

PROJELER
• Multi-Agent RAG recruitment assistant (açık kaynak katkı)
• Türkçe soru-cevap benchmark veri seti

DİL
Türkçe, İngilizce (C1)
""",
    ),
    "cv-can-ozturk-devops.pdf": (
        "CAN ÖZTÜRK — DevOps Engineer",
        """
İletişim: can.ozturk@ornek.com | Remote (TR)

ÖZET
5 yıl SRE/DevOps. Terraform, AWS, observability (Prometheus/Grafana),
GitOps (Argo CD). SLI/SLO kültürü.

TEKNİK BECERİLER
Linux, Bash, Python, Terraform, Ansible, AWS, Docker, Kubernetes, Helm,
Prometheus, Grafana, ELK, GitHub Actions, Argo CD

İŞ DENEYİMİ
DevOps Mühendisi — CloudScale (2020–Günümüz)
• Multi-account AWS landing zone, cost optimization %25.
• On-call rotasyonu ve incident runbook’ları.

Sistem Yöneticisi — HostLine (2018–2020)

EĞİTİM
Boğaziçi Üniversitesi — Bilgisayar Mühendisliği

DİL
Türkçe, İngilizce (B2)
""",
    ),
}

JOBS = {
    "ilan-senior-backend-fastapi.pdf": (
        "Senior Backend Engineer — NovaPay",
        """
Şirket: NovaPay | Lokasyon: İstanbul (hibrit) | Deneyim: 5+ yıl

NOVAPAY HAKKINDA
Ölçeklenebilir ödeme altyapısı sağlayan fintech scale-up.

SORUMLULUKLAR
• Python/FastAPI ile yüksek trafikli servisler tasarlama ve geliştirme
• PostgreSQL şema tasarımı, performans tuning
• Docker/Kubernetes deployment ve CI/CD süreçleri
• Kod review, teknik mentorluk

ARANAN NİTELİKLER
Zorunlu: Python, FastAPI veya Django, REST API, PostgreSQL, Docker, Git
Tercih: Kubernetes, AWS, Kafka, mikroservis mimarisi, pytest
Soft: iletişim, takım çalışması, problem çözme

DİL
İngilizce en az B2

SUNULANLAR
Rekabetçi maaş, özel sağlık, esnek saatler
""",
    ),
    "ilan-junior-ai-engineer.pdf": (
        "Junior AI Engineer — CogniHire",
        """
Şirket: CogniHire | Lokasyon: Remote (Türkiye) | Deneyim: 0–2 yıl

GÖREV
İK teknolojileri ekibinde RAG tabanlı aday analiz ürünü geliştirmek.

SORUMLULUKLAR
• PDF parsing, chunking, embedding pipeline
• LangChain / benzeri framework ile agent orchestration
• FastAPI backend entegrasyonu
• Model çıktısı doğrulama ve test setleri

ARANAN NİTELİKLER
Zorunlu: Python, temel ML/NLP, Git, REST API anlayışı
Tercih: LangChain, ChromaDB veya vector DB, LLM API (Gemini/OpenAI), Docker
Eğitim: Bilgisayar / Yapay Zeka / Veri Bilimi mezunu veya denk deneyim

DİL
Türkçe; teknik dokümantasyon için İngilizce

FAYDALAR
Remote-first, eğitim bütçesi, ESOP
""",
    ),
    "ilan-frontend-react-mid.pdf": (
        "Mid-Level React Developer — ShopVerse",
        """
Şirket: ShopVerse E-ticaret | Lokasyon: Ankara

SORUMLULUKLAR
• React + TypeScript ile müşteri ve satıcı panelleri
• Tasarım sistemi ve component library
• API entegrasyonu, performans optimizasyonu
• Code review

ARANAN NİTELİKLER
Zorunlu: React, TypeScript, HTML/CSS, Git, REST
Tercih: Vite, TanStack Query, accessibility, Jest/RTL
Minimum 2 yıl profesyonel frontend deneyimi

DİL
Türkçe
""",
    ),
    "ilan-devops-kubernetes.pdf": (
        "DevOps Engineer — CloudScale",
        """
Şirket: CloudScale | Lokasyon: Remote

SORUMLULUKLAR
• AWS altyapısı (Terraform IaC)
• Kubernetes cluster yönetimi, Helm charts
• CI/CD pipeline’ları, monitoring/alerting
• Güvenlik ve maliyet optimizasyonu

ARANAN NİTELİKLER
Zorunlu: Linux, Docker, Kubernetes, Terraform, AWS, scripting (Bash/Python)
Tercih: Prometheus, Grafana, Argo CD, GitHub Actions
Sertifika: AWS Associate veya CKA artı

DİL
İngilizce B2+
""",
    ),
}


def main() -> None:
    print("Örnek CV PDF'leri:")
    for name, (title, body) in CVS.items():
        write_pdf(CV_DIR / name, title, body)

    print("Örnek iş ilanı PDF'leri:")
    for name, (title, body) in JOBS.items():
        write_pdf(JOB_DIR / name, title, body)

    print("\nHazır. Klasör: samples/cv ve samples/job")


if __name__ == "__main__":
    main()