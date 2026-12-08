from __future__ import annotations

import json
import re

from app.core.logger import logger
from app.rag.retriever import retrieve

# Yaygın teknik beceriler (büyük/küçük harf duyarsız arama)
SKILL_LEXICON: tuple[str, ...] = (
    "python", "java", "javascript", "typescript", "react", "vue", "angular",
    "node", "nodejs", "fastapi", "django", "flask", "spring", "go", "golang",
    "rust", "c++", "c#", ".net", "sql", "postgresql", "mysql", "mongodb",
    "redis", "docker", "kubernetes", "k8s", "aws", "azure", "gcp", "terraform",
    "ci/cd", "git", "linux", "agile", "scrum", "machine learning", "deep learning",
    "pytorch", "tensorflow", "nlp", "llm", "rag", "langchain", "chromadb",
    "vector database", "rest", "graphql", "microservices", "kafka", "spark",
    "pandas", "numpy", "scikit-learn", "opencv", "tableau", "power bi",
    "english", "ingilizce", "almanca", "german", "communication", "leadership",
)

EXPERIENCE_HINTS = (
    "yıl", "year", "senior", "junior", "mid", "lead", "manager", "intern",
    "staj", "deneyim", "experience",
)

EDUCATION_HINTS = (
    "üniversite", "university", "bachelor", "master", "phd", "lisans", "yüksek lisans",
    " mühendis", "engineering", "computer science", "bilgisayar",
)


def _collect_context(collection_name: str, question: str) -> str:
    try:
        results = retrieve(question=question, collection_name=collection_name)
        docs = results.get("documents", [[]])[0]
        return "\n\n".join(docs)
    except Exception:
        logger.exception(f"Offline retrieval failed for {collection_name}")
        return ""


def _normalize(text: str) -> str:
    return text.lower()


def _find_skills(text: str) -> list[str]:
    normalized = _normalize(text)
    found: list[str] = []
    for skill in SKILL_LEXICON:
        pattern = re.escape(skill.lower())
        if re.search(rf"\b{pattern}\b", normalized) or skill.lower() in normalized:
            display = skill.upper() if len(skill) <= 4 else skill.title()
            if display not in found:
                found.append(display)
    return found


def _score_presence(text: str, hints: tuple[str, ...], base: int) -> int:
    normalized = _normalize(text)
    hits = sum(1 for h in hints if h in normalized)
    return min(100, base + hits * 8)


def build_offline_match_json() -> str:
    """
    RAG bağlamı + kural tabanlı skorlama ile Gemini benzeri JSON üretir.
    """

    logger.info("Offline matching analysis started.")

    cv_text = _collect_context(
        "cv_documents",
        "teknik beceriler deneyim projeler eğitim",
    )
    job_text = _collect_context(
        "job_documents",
        "gereksinimler nitelikler beceriler sorumluluklar",
    )

    if not cv_text.strip() or not job_text.strip():
        raise ValueError(
            "CV ve iş ilanı metni bulunamadı. Önce her iki PDF'i yükleyin."
        )

    cv_skills = _find_skills(cv_text)
    job_skills = _find_skills(job_text)

    matched = [s for s in job_skills if s in cv_skills]
    missing = [s for s in job_skills if s not in cv_skills]

    # İlan becerisi yoksa her iki metinden kesişim dene
    if not job_skills:
        job_skills = _find_skills(job_text + " " + cv_text)[:12]
        matched = cv_skills[:]
        missing = []

    tech_ratio = (len(matched) / max(len(job_skills), 1)) * 100
    technical_score = int(min(100, max(35, tech_ratio)))

    experience_score = _score_presence(cv_text, EXPERIENCE_HINTS, 45)
    education_score = _score_presence(cv_text, EDUCATION_HINTS, 40)
    project_score = _score_presence(cv_text, ("proje", "project", "product", "ürün"), 50)
    soft_score = _score_presence(
        cv_text,
        ("takım", "team", "iletişim", "communication", "lider", "leadership"),
        55,
    )
    language_score = _score_presence(
        cv_text,
        ("english", "ingilizce", "ielts", "toefl", "fluent", "b2", "c1"),
        50,
    )

    overall = int(
        (technical_score * 0.35)
        + (experience_score * 0.25)
        + (project_score * 0.15)
        + (education_score * 0.10)
        + (soft_score * 0.10)
        + (language_score * 0.05)
    )

    strengths: list[str] = []
    if matched:
        strengths.append(
            f"İlanla örtüşen teknik beceriler: {', '.join(matched[:8])}."
        )
    if experience_score >= 70:
        strengths.append("İş deneyimi pozisyon beklentileriyle uyumlu görünüyor.")
    if education_score >= 65:
        strengths.append("Eğitim geçmişi role uygun.")

    weaknesses: list[str] = []
    if missing:
        weaknesses.append(
            f"Eksik veya zayıf görünen beceriler: {', '.join(missing[:6])}."
        )
    if technical_score < 60:
        weaknesses.append("Teknik gereksinimlerin bir kısmı CV'de net değil.")

    interview_focus = (missing or matched)[:5]

    if overall >= 85:
        recommendation = "Strong Hire"
    elif overall >= 72:
        recommendation = "Hire"
    elif overall >= 55:
        recommendation = "Interview"
    else:
        recommendation = "Reject"

    summary = (
        "Çevrimdışı (yerel) analiz: CV ile iş ilanı semantik RAG bağlamı ve "
        "beceri sözlüğü ile karşılaştırıldı. "
        f"Genel uyum %{overall}; eşleşen {len(matched)} beceri, eksik {len(missing)} beceri."
    )

    payload = {
        "technical_score": technical_score,
        "experience_score": experience_score,
        "education_score": education_score,
        "project_score": project_score,
        "soft_skill_score": soft_score,
        "language_score": language_score,
        "overall_score": overall,
        "matched_skills": matched,
        "missing_skills": missing,
        "matched_projects": [],
        "matched_experience": [],
        "matched_certifications": [],
        "strengths": strengths or ["CV'de güçlü teknik sinyaller mevcut."],
        "weaknesses": weaknesses or ["Belirgin zayıf alan tespit edilmedi."],
        "improvements": missing[:5],
        "risks": weaknesses[:3],
        "interview_focus": interview_focus,
        "recommendation": recommendation,
        "summary": summary,
    }

    logger.info("Offline matching analysis completed.")
    return json.dumps(payload, ensure_ascii=False)