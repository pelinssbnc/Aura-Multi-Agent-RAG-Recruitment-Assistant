import type { ReactNode } from "react";
import { useThemeContext } from "../../hooks/ThemeProvider";
import "./auramatch-background.css";

type Props = {
  children: ReactNode;
  /** Nav'da ThemeSwitch varsa false bırakın (çift tema düğmesi olmasın). */
  showThemeSwitch?: boolean;
};

export function AuraBackground({ children, showThemeSwitch = false }: Props) {
  const { theme, toggle } = useThemeContext();

  return (
    <div className="auramatch-page" data-theme={theme}>
      <div className="auramatch-page__auras" aria-hidden="true">
        <div className="auramatch-aura auramatch-aura--1" />
        <div className="auramatch-aura auramatch-aura--2" />
        <div className="auramatch-aura auramatch-aura--3" />
        <div className="auramatch-aura auramatch-aura--4" />
      </div>
      <div className="auramatch-page__content">
        {showThemeSwitch && (
          <div className="auramatch-page__themebar">
            <button
              type="button"
              className="auramatch-page__themebutton"
              aria-label={theme === "dark" ? "Açık temaya geç" : "Koyu temaya geç"}
              onClick={toggle}
            >
              {theme === "dark" ? "Açık tema" : "Koyu tema"}
            </button>
          </div>
        )}
        {children}
      </div>
    </div>
  );
}

export default AuraBackground;