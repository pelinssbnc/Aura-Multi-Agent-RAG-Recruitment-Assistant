import { useEffect, useState } from "react";
import "./App.css";

import { uploadCV, uploadJob, analyzeMatch } from "./api";
import { AnalysisSteps } from "./components/AnalysisSteps";
import { MatchPreview } from "./components/MatchPreview";
import { ResultPanel } from "./components/ResultPanel";
import { ThemeSwitch } from "./components/ThemeSwitch";
import { UploadCard } from "./components/UploadCard";
import type { MatchingResult } from "./types";
import { useBackendHealth } from "./hooks/useBackendHealth";
import { BRAND_NAME, BRAND_TAGLINE } from "./brand";
import { validatePdfFile, PDF_MAX_LABEL } from "./utils/validatePdf";
import AuraBackground from "./components/aura/AuraBackground";

const HISTORY_KEY = "auramatch:lastResult";

function App() {
  const [cvFile, setCvFile] = useState<File | null>(null);
  const [jobFile, setJobFile] = useState<File | null>(null);
  const [errors, setErrors] = useState({ cv: "", job: "" });
  const [loading, setLoading] = useState(false);
  const [loadingStage, setLoadingStage] = useState("");
  const [globalError, setGlobalError] = useState("");
  const [analysisMode, setAnalysisMode] = useState<"cloud" | "offline" | "">("");
  const [durationMs, setDurationMs] = useState<number | null>(null);
  const [result, setResult] = useState<MatchingResult | null>(null);

  const { health, backendOnline, loading: healthLoading, refresh } = useBackendHealth();

  useEffect(() => {
    try {
      const raw = localStorage.getItem(HISTORY_KEY);
      if (raw) setResult(JSON.parse(raw) as MatchingResult);
    } catch {
      /* yoksay */
    }
  }, []);

  const choose = (which: "cv" | "job", file: File | null) => {
    if (loading) return;
    if (!file) {
      if (which === "cv") setCvFile(null);
      else setJobFile(null);
      setErrors((e) => ({ ...e, [which]: "" }));
      return;
    }
    const err = validatePdfFile(file);
    setErrors((e) => ({ ...e, [which]: err }));
    if (err) return;
    if (which === "cv") setCvFile(file);
    else setJobFile(file);
    setGlobalError("");
  };

  const ready = !!cvFile && !!jobFile && !errors.cv && !errors.job;

  const handleAnalyze = async () => {
    if (!cvFile || !jobFile) {
      setGlobalError("Başlamak için iki PDF seçin.");
      return;
    }
    if (!backendOnline) {
      setGlobalError("Backend'e ulaşılamıyor. Önce uvicorn ile API'yi başlatın.");
      return;
    }

    try {
      setLoading(true);
      setGlobalError("");
      setResult(null);
      setAnalysisMode("");
      setDurationMs(null);

      setLoadingStage("1 / 3 · CV okunuyor…");
      await uploadCV(cvFile);

      setLoadingStage("2 / 3 · İlan inceleniyor…");
      await uploadJob(jobFile);

      setLoadingStage("3 / 3 · Rapor hazırlanıyor…");
      const response = await analyzeMatch();
      setResult(response.report);
      setAnalysisMode(response.analysis_mode ?? health?.analysis_mode ?? "cloud");
      setDurationMs(response.duration_ms ?? null);
      localStorage.setItem(HISTORY_KEY, JSON.stringify(response.report));
      void refresh();
    } catch (err) {
      console.error(err);
      setGlobalError("Analiz başarısız. PDF'leri ve backend loglarını kontrol edin.");
    } finally {
      setLoading(false);
      setLoadingStage("");
    }
  };

  const modeLabel =
    health?.analysis_mode === "offline" || analysisMode === "offline"
      ? "Yerel analiz"
      : "Bulut (Gemini)";

  const apiOk = backendOnline && !healthLoading;
  const cloudMode =
    analysisMode === "cloud" || health?.analysis_mode === "cloud";

  const flowStatus = loading
    ? loadingStage
    : result
      ? "Analiz tamamlandı. Aşağıda gerçek eşleşme raporunuz var."
      : ready
        ? "İki belge de hazır. Eşleştirmeyi başlatabilirsiniz."
        : "Başlamak için iki PDF seçin.";

  return (
    <AuraBackground showThemeSwitch={false}>
    <div className="page">
      <header className="nav">
        <div className="navBrand">
          <span className="navMark">AM</span>
          <span className="navName">{BRAND_NAME}</span>
        </div>
        <div className="navActions">
          <ThemeSwitch />
          <span className={`navStatus ${apiOk ? "ok" : "bad"}`} title="API durumu">
            {healthLoading ? "…" : apiOk ? "Bağlı" : "API kapalı"}
          </span>
        </div>
      </header>

      <main className="main">
        <section className="hero">
          <p className="heroEyebrow">YETENEĞİN ÖTESİNDE BİR UYUM</p>
          <h1 className="heroTitle">{BRAND_TAGLINE}</h1>
        </section>

        <div className="matchFlowCard">
          <header className="matchFlowHead">
            <h2 className="matchFlowTitle">Yeni bir eşleşme keşfedin</h2>
            <span className="matchFlowSteps">01 CV · 02 İlan · 03 Analiz</span>
          </header>

          <div className="pickerRow">
            <UploadCard
              id="cv-upload"
              label="Adayın CV'si"
              description="Deneyimi ve yeteneği tanıyalım."
              file={cvFile}
              error={errors.cv}
              busy={loading}
              onFile={(f) => choose("cv", f)}
              onError={(msg) => setErrors((e) => ({ ...e, cv: msg }))}
            />
            <UploadCard
              id="job-upload"
              label="İş ilanı"
              description="Aradığınız kişiyi anlayalım."
              file={jobFile}
              error={errors.job}
              busy={loading}
              onFile={(f) => choose("job", f)}
              onError={(msg) => setErrors((e) => ({ ...e, job: msg }))}
            />
          </div>

          <div className="flowInfo" aria-live="polite">
            <strong>Canlı analiz</strong>
            <span>
              {" "}
              · Seçtiğiniz PDF'ler backend'e yüklenir; örnek rapor yalnızca analiz öncesi
              gösterilir.
            </span>
          </div>

          <div className="flowFooter">
            <span className="flowLimit">{PDF_MAX_LABEL}</span>
            <button
              type="button"
              className="cta cta--inline"
              disabled={loading || !ready || !backendOnline}
              onClick={() => void handleAnalyze()}
            >
              {loading ? "Eşleştiriliyor…" : "Eşleştirmeyi başlat"}
            </button>
          </div>

          <p className="flowStatus" role="status" aria-live="polite">
            {flowStatus}
            {loading && <AnalysisSteps stage={loadingStage} />}
          </p>

          {globalError && (
            <p className="alert" role="alert">
              {globalError}
            </p>
          )}
        </div>

        {result && !loading ? (
          <ResultPanel
            result={result}
            modeLabel={modeLabel}
            durationMs={durationMs}
            cloudMode={cloudMode}
          />
        ) : (
          !loading && <MatchPreview />
        )}
      </main>

      <footer className="foot muted">© {BRAND_NAME}</footer>
    </div>
    </AuraBackground>
  );
}

export default App;