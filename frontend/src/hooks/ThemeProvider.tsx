import { createContext, useContext, type ReactNode } from "react";
import { useTheme, type Theme } from "./useTheme";

type ThemeContextValue = {
  theme: Theme;
  toggle: () => void;
  ready: boolean;
};

const ThemeContext = createContext<ThemeContextValue | null>(null);

export function ThemeProvider({ children }: { children: ReactNode }) {
  const value = useTheme();
  return <ThemeContext.Provider value={value}>{children}</ThemeContext.Provider>;
}

export function useThemeContext(): ThemeContextValue {
  const ctx = useContext(ThemeContext);
  if (!ctx) {
    throw new Error("useThemeContext ThemeProvider içinde kullanılmalıdır.");
  }
  return ctx;
}