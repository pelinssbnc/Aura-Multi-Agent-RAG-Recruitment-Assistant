import time

from app.core.logger import logger

from app.rag.retriever import retrieve
from app.services.gemini_service import generate_response
from app.services.llm_provider import is_cloud_llm_available
from app.services.offline_matching_service import build_offline_match_json


def analyze_match() -> str:
    """
    CV ile iş ilanını tek Gemini çağrısıyla karşılaştırır.
    """

    logger.info("Matching Agent started.")

    if not is_cloud_llm_available():
        logger.info("Cloud LLM kapalı — offline matching kullanılıyor.")
        return build_offline_match_json()

    start_time = time.perf_counter()

    try:

        logger.info("Retrieving CV context...")

        cv_results = retrieve(
            question="Adayın teknik yetkinlikleri, deneyimleri ve güçlü yönleri",
            collection_name="cv_documents"
        )

        logger.info("Retrieving Job Description context...")

        job_results = retrieve(
            question="Pozisyonun teknik gereksinimleri ve beklentileri",
            collection_name="job_documents"
        )

        cv_context = "\n\n".join(cv_results["documents"][0])
        job_context = "\n\n".join(job_results["documents"][0])

        logger.info(
            f"CV Context Length: {len(cv_context)}"
        )

        logger.info(
            f"Job Context Length: {len(job_context)}"
        )

        prompt = f"""
Sen kıdemli bir Technical Recruiter ve AI Hiring Specialist'sin.

Görevin adayın CV'sini iş ilanı ile objektif olarak karşılaştırmaktır.

========================
CV
========================

{cv_context}

========================
JOB DESCRIPTION
========================

{job_context}

Analizini yalnızca aşağıdaki JSON formatında döndür.

{{
    "technical_score": 0,
    "experience_score": 0,
    "education_score": 0,
    "project_score": 0,
    "soft_skill_score": 0,
    "language_score": 0,

    "overall_score": 0,

    "matched_skills": [],
    "missing_skills": [],

    "matched_projects": [],
    "matched_experience": [],
    "matched_certifications": [],

    "strengths": [],
    "weaknesses": [],
    "improvements": [],
    "risks": [],

    "interview_focus": [],

    "recommendation": "",

    "summary": ""
}}

Kurallar:

1. Sadece geçerli JSON döndür.

2. Markdown kullanma.

3. Kod bloğu kullanma.

4. JSON dışına hiçbir açıklama ekleme.

5. Tüm skorlar 0-100 arasında integer olsun.

6. overall_score genel uyumu temsil etsin.

7. recommendation sadece şu değerlerden biri olsun:

- Strong Hire
- Hire
- Interview
- Reject

Alan Açıklamaları

technical_score:
Teknik becerilerin iş ilanını karşılama oranı.

experience_score:
İş deneyiminin uygunluğu.

education_score:
Eğitim geçmişinin uygunluğu.

project_score:
Projelerin pozisyona uygunluğu.

soft_skill_score:
İletişim, takım çalışması ve problem çözme gibi yetkinliklerin değerlendirilmesi.

language_score:
Yabancı dil uygunluğu.

matched_skills:
İş ilanıyla eşleşen teknik beceriler.

missing_skills:
Eksik teknik beceriler.

matched_projects:
İş ilanıyla ilişkili projeler.

matched_experience:
İlgili iş deneyimleri.

matched_certifications:
Pozisyonla ilgili sertifikalar.

strengths:
Adayın en güçlü yönleri.

weaknesses:
Adayın geliştirmesi gereken yönleri.

improvements:
Eksik görülen teknik veya profesyonel gelişim alanları.

risks:
İşe alım açısından risk oluşturabilecek maddeler.

interview_focus:
Teknik mülakatta özellikle sorulması gereken konular.

summary:
En fazla 5 cümle.

Değerlendirmeyi yalnızca verilen CV ve Job Description bilgilerine göre yap.
Bilgisi olmayan hiçbir şeyi tahmin etme veya uydurma.
"""

        logger.info("Sending matching prompt to Gemini.")

        response = generate_response(prompt)

        elapsed = time.perf_counter() - start_time

        logger.info(
            f"Matching Agent completed successfully. "
            f"Time: {elapsed:.2f} sec"
        )

        return response

    except Exception:
        logger.exception("Matching Agent failed — offline fallback deneniyor.")
        return build_offline_match_json()