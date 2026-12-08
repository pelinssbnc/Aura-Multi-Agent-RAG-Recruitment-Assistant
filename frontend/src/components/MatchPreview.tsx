export function MatchPreview() {
  const metrics = [
    { label: "Teknik", val: 92 },
    { label: "Deneyim", val: 85 },
    { label: "Proje", val: 88 },
    { label: "Sosyal beceri", val: 81 },
    { label: "Eğitim", val: 76 },
    { label: "Dil", val: 90 },
  ];

  const skills = ["React", "TypeScript", "Next.js", "Figma", "Mentorluk"];

  return (
    <section id="ornek-rapor" className="previewSection" aria-label="Örnek eşleşme">
      <div className="previewHeading">
        <p className="sectionEyebrow">Bir eşleşme nasıl görünür?</p>
        <span className="sampleBadge">ÖRNEK</span>
      </div>
      <p className="previewNote text-secondary">
        Gerçek analiz sonucu geldiğinde bu alanın yerini alır.
      </p>
      <div className="matchCard is-preview">
        <div className="matchTop">
          <div className="scoreDisc scoreDisc--static">
            <span className="scoreDiscVal">
              86<span className="scoreDiscOf">/100</span>
            </span>
            <span className="scoreDiscLbl">QUALITY SCORE</span>
          </div>
          <div className="matchHead">
            <span className="pill pill-green">Güçlü bir eşleşme!</span>
            <h3 className="matchName">Deniz Yılmaz</h3>
            <p className="matchRole text-secondary">
              Senior Frontend Developer — Ürün &amp; Teknoloji
            </p>
            <p className="matchSummary text-secondary">
              Örnek metin: İlandaki 6 temel becerinin 5&apos;i CV&apos;de bulundu.
            </p>
          </div>
        </div>
        <div className="metricRow">
          {metrics.map((m) => (
            <div key={m.label} className="metricCell">
              <span className="metricVal">{m.val}</span>
              <span className="metricLbl">{m.label}</span>
            </div>
          ))}
        </div>
        <div className="skillRow">
          {skills.map((s) => (
            <span key={s} className="pill pill-green-outline">
              {s}
            </span>
          ))}
        </div>
      </div>
    </section>
  );
}