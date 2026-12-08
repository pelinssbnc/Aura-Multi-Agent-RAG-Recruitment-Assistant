import { useEffect, useState } from "react";

const KEY = "auramatch-theme";

export type Theme = "dark" | "light";

function initialTheme(): Theme | null {
  try {
    const stored = localStorage.getItem(KEY);
    if (stored === "light" || stored === "dark") return stored;
  } catch {
    /* yoksay */
  }
  return null;
}

function systemTheme(): Theme {
  if (typeof window === "undefined") return "dark";
  return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

export function useTheme() {
  const [theme, setTheme] = useState<Theme | null>(() => initialTheme());
  const [ready, setReady] = useState(false);

  useEffect(() => {
    setReady(true);
  }, [theme]);

  useEffect(() => {
    if (!ready || theme === null) return;
    try {
      localStorage.setItem(KEY, theme);
    } catch {
      /* yoksay */
    }
  }, [theme, ready]);

  const toggle = () => {
    const current = theme ?? systemTheme();
    setTheme(current === "dark" ? "light" : "dark");
  };

  const resolved: Theme = theme ?? (ready ? systemTheme() : "dark");

  return { theme: resolved, toggle, ready };
}