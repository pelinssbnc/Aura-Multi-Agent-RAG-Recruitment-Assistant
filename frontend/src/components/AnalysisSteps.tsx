const STEPS = [
  { id: "cv", label: "CV okunuyor", match: /1\s*\/\s*3|cv/i },
  { id: "job", label: "İlan inceleniyor", match: /2\s*\/\s*3|ilan/i },
  { id: "report", label: "Rapor hazırlanıyor", match: /3\s*\/\s*3|rapor|hazırlanıyor/i },
];

export function AnalysisSteps({ stage }: { stage: string }) {
  const activeIndex = STEPS.findIndex((s) => s.match.test(stage));
  const current = activeIndex === -1 ? 0 : activeIndex;

  return (
    <ol className="stepList" aria-label="Analiz ilerlemesi">
      {STEPS.map((step, index) => {
        const state =
          index < current ? "done" : index === current ? "active" : "pending";
        return (
          <li key={step.id} className={`stepItem step-${state}`}>
            <span className="stepDot" aria-hidden />
            <span className="stepLabel">{step.label}</span>
          </li>
        );
      })}
    </ol>
  );
}