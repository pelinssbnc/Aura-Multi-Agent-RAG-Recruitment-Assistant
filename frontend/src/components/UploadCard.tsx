import { useRef, useState, type DragEvent } from "react";
import { formatFileSize } from "../utils/format";

type Props = {
  id: string;
  label: string;
  description: string;
  file: File | null;
  error: string;
  busy: boolean;
  onFile: (file: File | null) => void;
  onError: (msg: string) => void;
};

export function UploadCard({
  id,
  label,
  description,
  file,
  error,
  busy,
  onFile,
  onError,
}: Props) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [over, setOver] = useState(false);

  const pickPdf = (picked: File) => {
    if (busy) return;
    onFile(picked);
  };

  const onDrop = (e: DragEvent<HTMLElement>) => {
    e.preventDefault();
    setOver(false);
    if (busy) return;
    const picked = e.dataTransfer.files?.[0];
    if (picked) pickPdf(picked);
  };

  const remove = () => {
    onFile(null);
    onError("");
    if (inputRef.current) inputRef.current.value = "";
  };

  return (
    <section
      className={`picker ${over ? "picker--over" : ""}`}
      aria-label={label}
      onDragOver={(e) => {
        e.preventDefault();
        if (!busy) setOver(true);
      }}
      onDragLeave={() => setOver(false)}
      onDrop={onDrop}
    >
      <input
        ref={inputRef}
        id={id}
        type="file"
        accept=".pdf,application/pdf"
        disabled={busy}
        className="srOnly"
        aria-label={`${label} PDF seç`}
        onChange={(e) => {
          const f = e.target.files?.[0];
          if (f) pickPdf(f);
          e.target.value = "";
        }}
      />
      <span className="pickerBadge" aria-hidden="true">
        PDF
      </span>
      <h3 className="pickerTitle">{label}</h3>
      <p className="pickerDesc">{description}</p>
      {file && (
        <div className="pickerFile">
          <strong>{file.name}</strong>
          <div className="pickerMeta">
            {formatFileSize(file.size)} · Cihazınızda seçildi, analiz için gönderilir
          </div>
        </div>
      )}
      <div className="pickerActions">
        <button
          type="button"
          className="btnSurface"
          disabled={busy}
          onClick={() => inputRef.current?.click()}
        >
          {file ? "Değiştir" : "PDF seçin"}
        </button>
        {file && (
          <button
            type="button"
            className="btnSurface btnSurface--ghost"
            disabled={busy}
            onClick={remove}
          >
            Kaldır
          </button>
        )}
      </div>
      <p className="pickerHint" role={error ? "alert" : undefined}>
        {error || "veya dosyanızı buraya sürükleyin"}
      </p>
    </section>
  );
}