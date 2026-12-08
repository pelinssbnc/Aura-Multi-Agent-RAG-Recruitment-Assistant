import { useThemeContext } from "../hooks/ThemeProvider";

type Props = {
  className?: string;
};

export function ThemeSwitch({ className }: Props) {
  const { theme, toggle, ready } = useThemeContext();

  const label = !ready
    ? "Tema değiştir"
    : theme === "dark"
      ? "Açık tema"
      : "Koyu tema";

  return (
    <button
      type="button"
      className={className ?? "themeSwitch"}
      aria-label="Açık ve koyu tema arasında geçiş yap"
      onClick={toggle}
    >
      {label}
    </button>
  );
}