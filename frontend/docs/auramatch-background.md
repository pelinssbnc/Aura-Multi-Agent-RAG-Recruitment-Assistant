# AuraMatch arka planı — React + Vite

Bu paket yalnızca **arka plan auraları**, **renk token’ları** ve (isteğe bağlı) **tema geçişini** sağlar.
Mevcut sayfa içeriğini silmez.

Kaynak dosyalar: `src/components/aura/AuraBackground.tsx`, `src/components/aura/auramatch-background.css`.

## Kurulum (bu projede)

`App.tsx` içeriği `AuraBackground` ile sarılıdır:

```tsx
import AuraBackground from "./components/aura/AuraBackground";

export default function App() {
  return (
    <AuraBackground showThemeSwitch={false}>
      {/* header, yükleme, rapor */}
    </AuraBackground>
  );
}
```

Nav’daki `ThemeSwitch` kullanılıyorsa `showThemeSwitch={false}` olmalıdır (çift düğme olmasın).

## Renkler

Tema değişkenleri `.auramatch-page` üzerinde tanımlıdır. Bileşenlerde sabit renk yerine:

- `var(--am-surface)`, `var(--am-ink)`, `var(--am-line)`, `var(--am-muted)`, `var(--am-accent)`

Ana sarmalayıcı şeffaf değilse auralar görünmez; **kartlar opak kalabilir** — auralar kartların çevresinde görünür.

## Tema

Tercih `localStorage` anahtarı: `auramatch-theme`. İlk açılış: kayıtlı tercih, yoksa sistem teması (`useTheme`).

## Yoğunluk

`--am-aura-strength` (varsayılan `0.85`) alt auraların opğunluğu. Üst aura (`--1`) her zaman tam opaklıkta.

Mobilde sol orta aura `top: 1150px`; rapor bölümü farklı yükseklikteyse `auramatch-background.css` içinde ayarlayın.

## Görünmüyorsa

- CSS import yolu doğru mu?
- İçerik `AuraBackground` içinde mi?
- `pageGlow` gibi sayfayı kaplayan opak gradient kaldırıldı mı?
- `#root` üzerinde daraltıcı `max-width` / `body` flex ortalama var mı? (kaldırılmalı)