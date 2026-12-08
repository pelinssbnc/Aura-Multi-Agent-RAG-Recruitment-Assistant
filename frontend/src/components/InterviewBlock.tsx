import { CopyButton } from "./CopyButton";

function questionCategory(index: number): string {
  const cats = ["Kültür & iletişim", "Teknik derinlik", "Liderlik & potansiyel"];
  return cats[index % cats.length];
}

type Props = {
  questions: string[];
};

export function InterviewBlock({ questions }: Props) {
  const copyAllBody = questions.map((q, i) => `${i + 1}. ${q}`).join("\n\n");

  if (questions.length === 0) {
    return (
      <p className="muted" style={{ marginTop: 16 }}>
        Henüz mülakat sorusu üretilmedi.
      </p>
    );
  }

  return (
    <div className="interviewBlock">
      <div className="interviewHead">
        <div>
          <h4 className="interviewTitle">Daha iyi sorular, daha anlamlı görüşmeler</h4>
          <p className="interviewLead text-secondary">
            Soruları tek tek veya toplu kopyalayıp mülakat notlarınıza ekleyin.
          </p>
        </div>
        <CopyButton content={copyAllBody} label="Tümünü kopyala" />
      </div>
      <ul className="interviewCards">
        {questions.map((q, index) => (
          <li key={`${index}-${q.slice(0, 16)}`} className="interviewCard">
            <span className="interviewIdx">{index + 1}</span>
            <div className="interviewBody">
              <span className="interviewCat">{questionCategory(index)}</span>
              <p className="interviewQ">{q}</p>
            </div>
            <CopyButton
              content={q}
              label="Kopyala"
              aria-label={`Soru ${index + 1} kopyala`}
            />
          </li>
        ))}
      </ul>
    </div>
  );
}