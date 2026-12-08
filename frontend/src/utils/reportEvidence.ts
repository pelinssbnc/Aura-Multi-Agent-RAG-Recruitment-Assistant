import type { MatchingResult } from "../types";

export function buildScoreEvidence(result: MatchingResult): string[] {
  const matched = result.matched_skills?.length ?? 0;
  const missing = result.missing_skills?.length ?? 0;
  const jobTotal = matched + missing;

  const lines: string[] = [];

  if (jobTotal > 0) {
    lines.push(
      `İlanda vurgulanan ${jobTotal} temel becerinin ${matched}’i CV’de geçiyor` +
        (missing > 0 ? `; ${missing} beceri belgede zayıf veya yok.` : ".")
    );
  } else if (matched > 0) {
    lines.push(`CV’de ${matched} adet ilanla örtüşen beceri saptandı.`);
  }

  if (result.technical_score >= 75) {
    lines.push(`Teknik uyum skoru %${result.technical_score} — rol gereksinimleriyle uyumlu.`);
  } else if (result.technical_score > 0) {
    lines.push(`Teknik uyum %${result.technical_score}; mülakatta derinlik doğrulanmalı.`);
  }

  if (result.experience_score >= 70) {
    lines.push(`Deneyim skoru %${result.experience_score} — ilanla örtüşen iş geçmişi sinyalleri var.`);
  }

  const topMetric = [
    { label: "proje", val: result.project_score },
    { label: "eğitim", val: result.education_score },
    { label: "iletişim/soft skill", val: result.soft_skill_score },
  ]
    .filter((m) => m.val >= 70)
    .map((m) => m.label);

  if (topMetric.length > 0) {
    lines.push(`Güçlü alanlar: ${topMetric.join(", ")}.`);
  }

  return lines.slice(0, 4);
}

export function shouldShowConfidence(
  score: number,
  cloudMode: boolean
): boolean {
  return cloudMode && score > 0 && score < 100;
}