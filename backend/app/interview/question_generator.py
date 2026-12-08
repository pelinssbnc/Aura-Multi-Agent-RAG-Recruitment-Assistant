from __future__ import annotations

import json

from app.core.logger import logger
from app.core.settings import InterviewConfig

from app.schemas.matching_result import MatchingResult

from app.services.gemini_service import generate_json, generate_response
from app.services.json_parser import extract_json_object
from app.services.llm_provider import is_cloud_llm_available

from app.exceptions.custom_exceptions import (
    InterviewGenerationError,
)


class InterviewQuestionGenerator:
    """
    Eksik beceriler ve role göre mülakat soruları üretir.
  Bulut modda Gemini; aksi halde yedek şablon.
    """

    @classmethod
    def generate(cls, report: MatchingResult) -> list[str]:
        logger.info("Generating interview questions.")

        if not is_cloud_llm_available():
            logger.info("Cloud kapalı — yedek mülakat soruları.")
            return cls._generate_offline(report)

        prompt = cls._build_cloud_prompt(report)

        try:
            questions = cls._generate_with_gemini(prompt)
            questions = cls._normalize_questions(questions, report)
            logger.info(f"{len(questions)} Gemini mülakat sorusu üretildi.")
            return questions
        except Exception as exc:
            logger.exception("Gemini mülakat üretimi başarısız, metin modu deneniyor.")
            try:
                raw = generate_response(prompt)
                data = extract_json_object(raw)
                questions = data.get("questions", [])
                questions = cls._normalize_questions(questions, report)
                return questions
            except Exception as inner:
                logger.exception("Metin modu da başarısız.")
                raise InterviewGenerationError(
                    "Mülakat soruları üretilemedi. GOOGLE_API_KEY ve GEMINI_MODEL "
                    f"kontrol edin. Detay: {inner}"
                ) from exc

    @staticmethod
    def _build_cloud_prompt(report: MatchingResult) -> str:
        count = InterviewConfig.QUESTION_COUNT
        ctx = {
            "özet": report.summary,
            "genel_skor": report.overall_score,
            "teknik_skor": report.technical_score,
            "öneri": report.recommendation,
            "eşleşen_beceriler": report.matched_skills,
            "eksik_beceriler": report.missing_skills,
            "güçlü_yönler": report.strengths,
            "zayıf_yönler": report.weaknesses,
            "mülakat_odak": report.interview_focus,
            "riskler": report.risks,
        }

        return f"""
Sen kıdemli bir teknik işe alım mülakatçısısın (Türkiye pazarı, Türkçe sorular).

Aşağıdaki aday analizine göre tam {count} adet mülakat sorusu yaz.

BAĞLAM (JSON):
{json.dumps(ctx, ensure_ascii=False)}

İSTEKLER:
1. Sorular Türkçe olsun; kısa başlık + net soru gövdesi (tek cümle veya iki cümle).
2. En az {max(2, count // 2)} soru teknik/deep-dive olsun (eksik beceriler ve mülakat odağından).
3. En az 1 soru davranışsal olsun (STAR tarzı, geçmiş deneyim).
4. En az 1 soru role özel senaryo sorusu olsun ("X durumunda nasıl yaklaşırsınız?").
5. Aynı konuyu tekrarlama; generic "neden bu role başvurdunuz" tek başına yeterli değil.
6. CV'de görülmeyen bilgiyi varsayma; sorular doğrulayıcı olsun.

Yanıt yalnızca şu JSON:
{{
  "questions": [
    "Soru 1...",
    "Soru 2..."
  ]
}}
""".strip()

    @classmethod
    def _generate_with_gemini(cls, prompt: str) -> list[str]:
        raw = generate_json(prompt)
        data = extract_json_object(raw)
        questions = data.get("questions")
        if not isinstance(questions, list):
            raise InterviewGenerationError("'questions' listesi bekleniyor.")
        return questions

    @classmethod
    def _normalize_questions(
        cls,
        questions: list,
        report: MatchingResult,
    ) -> list[str]:
        cleaned: list[str] = []
        for q in questions:
            if not isinstance(q, str):
                continue
            text = q.strip()
            if len(text) < 12:
                continue
            if text not in cleaned:
                cleaned.append(text)

        if len(cleaned) < InterviewConfig.QUESTION_COUNT:
            for extra in cls._generate_offline(report):
                if len(cleaned) >= InterviewConfig.QUESTION_COUNT:
                    break
                if extra not in cleaned:
                    cleaned.append(extra)

        return cleaned[: InterviewConfig.QUESTION_COUNT]

    @staticmethod
    def _generate_offline(report: MatchingResult) -> list[str]:
        """API yokken kullanılan basit yedek."""
        questions: list[str] = []

        for skill in report.missing_skills[: InterviewConfig.QUESTION_COUNT]:
            questions.append(
                f"[Teknik] {skill}: Bu beceriyi hangi projede kullandınız? "
                "Ölçek, ekip boyutu ve karşılaştığınız teknik zorlukları anlatın."
            )

        for topic in report.interview_focus:
            if len(questions) >= InterviewConfig.QUESTION_COUNT:
                break
            questions.append(
                f"[Senaryo] {topic} ile ilgili production ortamında yaşadığınız "
                "bir sorunu nasıl teşhis ve çözdünüz?"
            )

        for weakness in report.weaknesses[:2]:
            if len(questions) >= InterviewConfig.QUESTION_COUNT:
                break
            questions.append(
                f"[Gelişim] {weakness} — bu alanda son 6 ayda ne yaptınız?"
            )

        fallbacks = [
            "[Davranışsal] Zaman baskısı altında önceliklendirme yaptığınız bir sprinti anlatın.",
            "[Teknik] Sisteminizi production'a taşırken aldığınız test ve gözlem önlemleri nelerdi?",
        ]
        for fb in fallbacks:
            if len(questions) >= InterviewConfig.QUESTION_COUNT:
                break
            questions.append(fb)

        return questions[: InterviewConfig.QUESTION_COUNT]