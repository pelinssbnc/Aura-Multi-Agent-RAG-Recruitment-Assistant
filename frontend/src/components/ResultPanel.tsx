import type { MatchingResult } from "../types";
import { InterviewBlock } from "./InterviewBlock";
import { buildScoreEvidence, shouldShowConfidence } from "../utils/reportEvidence";

const SCORE_METRICS: { key: keyof MatchingResult; label: string }[] = [
  { key: "technical_score", label: "Teknik" },
  { key: "experience_score", label: "Deneyim" },
  { key: "project_score", label: "Proje" },
  { key: "soft_skill_score", label: "Sosyal beceri" },
  { key: "education_score", label: "Eğitim" },
  { key: "language_score", label: "Dil" },
];

function recLabel(rec: string): string {
  switch (rec) {
    case "Strong Hire":
      return "Güçlü bir eşleşme!";
    case "Hire":
      return "İşe alım önerilir";
    case "Interview":
      return "Mülakat önerilir";
    case "Reject":
      return "Uyum düşük";
    default:
      return rec;
  }
}

function recPillClass(rec: string): string {
  if (rec === "Strong Hire" || rec === "Hire") return "pill pill-green";
  if (rec === "Interview") return "pill pill-amber";
  return "pill pill-muted";
}

type Props = {
  result: MatchingResult;
  modeLabel: string;
  durationMs: number | null;
  cloudMode: boolean;
};

export function ResultPanel({ result, modeLabel, durationMs, cloudMode }: Props) {
  const radius = 52;
  const circumference = 2 * Math.PI * radius;
  const evidence = buildScoreEvidence(result);
  const showConfidence = shouldShowConfidence(result.confidence_score, cloudMode);

  return (
    <section className="resultSection fadeIn">
      <p className="sectionEyebrow">Analiz tamamlandı</p>
      <article className="matchCard">
        <div className="matchTop">
          <div className="scoreDisc">
            <svg className="scoreDiscSvg" viewBox="0 0 120 120" aria-hidden>
              <circle cx="60" cy="60" r={radius} className="scoreDiscTrack" />
              <circle
                cx="60"
                cy="60"
                r={radius}
                className="scoreDiscArc"
                strokeDasharray={circumference}
                strokeDashoffset={circumference - (circumference * result.overall_score) / 100}
              />
            </svg>
            <span className="scoreDiscVal">
              {result.overall_score}
              <span className="scoreDiscOf">/100</span>
            </span>
            <span className="scoreDiscLbl">QUALITY SCORE</span>
          </div>
          <div className="matchHead">
            <span className={recPillClass(result.recommendation)}>
              {recLabel(result.recommendation)}
            </span>
            <h3 className="matchName">Aday profili</h3>
            <p className="matchRole text-secondary">
              {modeLabel}
              {showConfidence && ` · Güven %${result.confidence_score}`}
              {durationMs != null && ` · ${Math.round(durationMs / 1000)} sn`}
            </p>
            <p className="matchSummary">{result.summary}</p>
            {evidence.length > 0 && (
              <ul className="evidenceList">
                {evidence.map((line) => (
                  <li key={line}>{line}</li>
                ))}
              </ul>
            )}
          </div>
        </div>

        <div className="metricRow">
          {SCORE_METRICS.map(({ key, label }) => (
            <div key={label} className="metricCell">
              <span className="metricVal">{Number(result[key] ?? 0)}</span>
              <span className="metricLbl">{label}</span>
            </div>
          ))}
        </div>

        <div className="splitGrid">
          <div className="panel">
            <h4 className="panelTitle">Becerilerin ortak noktası</h4>
            <div className="skillRow">
              {(result.matched_skills ?? []).map((s) => (
                <span key={s} className="pill pill-green-outline">
                  {s}
                </span>
              ))}
              {(result.matched_skills ?? []).length === 0 && (
                <span className="text-secondary">Eşleşen beceri listelenmedi.</span>
              )}
            </div>
            {(result.missing_skills ?? []).length > 0 && (
              <>
                <h4 className="panelTitle mt">Gelişim için alanlar</h4>
                <div className="skillRow">
                  {result.missing_skills.map((s) => (
                    <span key={s} className="pill pill-neutral">
                      {s}
                    </span>
                  ))}
                </div>
              </>
            )}
          </div>

          <div className="panel">
            <h4 className="panelTitle">İş birliği ve çalışma biçimi</h4>
            <p className="panelHint text-secondary">
              CV metninden çıkarılan gözlemler; kişilik varsayımı değildir.
            </p>
            <ul className="insightList">
              {(result.strengths ?? []).slice(0, 4).map((item) => (
                <li key={item}>
                  <span className="dot dot-green" />
                  {item}
                </li>
              ))}
              {(result.strengths ?? []).length === 0 && (
                <li className="text-secondary">Belgeye dayalı güçlü yön bulunamadı.</li>
              )}
            </ul>
            {(result.weaknesses ?? []).length > 0 && (
              <>
                <h4 className="panelTitle mt">Mülakatta doğrulanacak noktalar</h4>
                <ul className="insightList">
                  {result.weaknesses.slice(0, 3).map((item) => (
                    <li key={item}>
                      <span className="dot dot-neutral" />
                      {item}
                    </li>
                  ))}
                </ul>
              </>
            )}
          </div>
        </div>

        <InterviewBlock questions={result.interview_questions ?? []} />
      </article>
    </section>
  );
}