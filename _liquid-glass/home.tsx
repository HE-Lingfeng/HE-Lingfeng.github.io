import { useEffect, useState } from "react";
import { createPortal } from "react-dom";
import { createRoot } from "react-dom/client";
import { GlassLayer } from "./vendor/liquid-glass/glass-layer";
import { GlassLens } from "./vendor/liquid-glass/glass-lens";
import { Switch } from "./vendor/liquid-glass/controls/Switch";

const nav = document.querySelector<HTMLElement>(".home .site-nav")!;
const contactButton = document.querySelector<HTMLElement>(".hero-actions [data-glass-host]")!;
const themeSwitch = document.querySelector<HTMLElement>(".theme-switch-control")!;
const currentLink = () => nav.querySelector<HTMLAnchorElement>("a[aria-current]");

function ThemeSwitch() {
  const root = document.documentElement;
  const [theme, setTheme] = useState(root.dataset.theme === "light" ? "light" : "dark");
  const changeTheme = (dark: boolean) => {
    const next = dark ? "dark" : "light";
    root.dataset.theme = next;
    setTheme(next);
    try {
      localStorage.setItem("theme", next);
    } catch {
      // The current page can still switch themes when storage is unavailable.
    }
  };
  const accent = getComputedStyle(root).getPropertyValue("--accent").trim();

  return <Switch label="Dark mode" checked={theme === "dark"} color={accent} onChange={changeTheme} />;
}

function HomeGlass() {
  const [selected, setSelected] = useState(currentLink);

  useEffect(() => {
    const sync = () => setSelected(currentLink());
    const observer = new MutationObserver(sync);
    observer.observe(nav, { subtree: true, attributes: true, attributeFilter: ["aria-current"] });
    sync();
    return () => observer.disconnect();
  }, []);

  return (
    <>
      {createPortal(<GlassLens value={selected?.hash ?? null} />, nav)}
      {selected && createPortal(<span data-glass-highlight="" aria-hidden="true" />, selected)}
      {createPortal(<GlassLayer material="tinted" pull={false} />, contactButton)}
      {createPortal(<ThemeSwitch />, themeSwitch)}
    </>
  );
}

createRoot(document.createElement("div")).render(<HomeGlass />);
