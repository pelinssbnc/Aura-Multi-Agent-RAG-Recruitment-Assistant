import { useEffect, useRef, useState } from "react";

type Props = {
  content: string;
  label?: string;
  className?: string;
  onCopied?: () => void;
  "aria-label"?: string;
};

export function CopyButton({
  content,
  label = "Kopyala",
  className,
  onCopied,
  "aria-label": ariaLabel,
}: Props) {
  const [status, setStatus] = useState("");
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(
    () => () => {
      if (timer.current) clearTimeout(timer.current);
    },
    []
  );

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(content);
      setStatus("Kopyalandı");
      onCopied?.();
    } catch {
      setStatus("Kopyalanamadı; metni seçin");
    }
    if (timer.current) clearTimeout(timer.current);
    timer.current = setTimeout(() => setStatus(""), 2500);
  };

  return (
    <button
      type="button"
      className={className ?? "copyButton"}
      onClick={() => void copy()}
      aria-live="polite"
      aria-label={ariaLabel}
    >
      {status || label}
    </button>
  );
}