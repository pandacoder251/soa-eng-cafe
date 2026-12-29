import { useEffect, useState } from "react";
import Header from "./components/Header.jsx";
import Hero from "./components/Hero.jsx";
import About from "./components/About.jsx";
import Substack from "./components/Substack.jsx";
import Events from "./pages/Event.jsx";
import NewsletterCard from "./components/Newsletter_card.jsx";
import Newsletter from "./pages/Newsletter.jsx";
import Core from "./pages/Core.jsx";
import Spotlight from "./pages/Spotlight.jsx";
import Founder from "./pages/Founder.jsx";
import SeasonalLayer from "./components/seasonal/SeasonalLayer.jsx";

export default function App() {
  const [theme, setTheme] = useState(
    () => localStorage.getItem("soa-theme") || "light",
  );
  const isNewsletterPage =
    window.location.pathname.replace(/\/+$/, "") === "/newsletter";
  const isEventsPage =
    window.location.pathname.replace(/\/+$/, "") === "/events";
  const isCorePage =
    window.location.pathname.replace(/\/+$/, "") === "/core";
  const isSpotlightPage =
    window.location.pathname.replace(/\/+$/, "") === "/spotlight";
  const isFounderPage =
    window.location.pathname.replace(/\/+$/, "") === "/founder";

  useEffect(() => {
    document.body.dataset.theme = theme;
    localStorage.setItem("soa-theme", theme);
  }, [theme]);

  useEffect(() => {
    const isProtectedTarget = (target) => {
      if (!(target instanceof Element)) {
        return false;
      }

      if (
        target.closest(
          "img, video, audio, iframe, object, embed, canvas, svg",
        )
      ) {
        return true;
      }

      const anchor = target.closest("a[href]");
      if (!anchor) {
        return false;
      }

      const href = (anchor.getAttribute("href") || "").toLowerCase();
      return href.includes(".pdf") || href.includes("/media/");
    };
    const preventProtectedDownload = (event) => {
      if (isProtectedTarget(event.target)) {
        event.preventDefault();
      }
    };
    const selectionContainsMedia = () => {
      const selection = window.getSelection();
      if (!selection || selection.rangeCount === 0) {
        return false;
      }

      const media = document.querySelectorAll(
        "img, video, audio, iframe, object, embed, canvas, svg",
      );
      for (let index = 0; index < selection.rangeCount; index += 1) {
        const range = selection.getRangeAt(index);
        for (const element of media) {
          if (range.intersectsNode(element)) {
            return true;
          }
        }
      }
      return false;
    };
    const preventProtectedCopy = (event) => {
      const activeElement = document.activeElement;
      const selection = window.getSelection();
      const hasSelection =
        selection && !selection.isCollapsed && selection.rangeCount > 0;
      const activeMedia =
        activeElement instanceof Element &&
        activeElement.closest(
          "img, video, audio, iframe, object, embed, canvas, svg",
        );

      if ((activeMedia && !hasSelection) || selectionContainsMedia()) {
        event.preventDefault();
      }
    };
    const preventShortcut = (event) => {
      const commandKey = event.ctrlKey || event.metaKey;
      const blocked =
        event.key === "F12" ||
        (commandKey &&
          ["s", "p", "u"].includes(event.key.toLowerCase())) ||
        (commandKey &&
          event.shiftKey &&
          ["i", "j", "c"].includes(event.key.toLowerCase()));

      if (blocked) {
        event.preventDefault();
      }
    };

    document.body.classList.add("protected-content");
    document.addEventListener("contextmenu", preventProtectedDownload);
    document.addEventListener("dragstart", preventProtectedDownload);
    document.addEventListener("copy", preventProtectedCopy);
    document.addEventListener("keydown", preventShortcut);

    return () => {
      document.body.classList.remove("protected-content");
      document.removeEventListener(
        "contextmenu",
        preventProtectedDownload,
      );
      document.removeEventListener(
        "dragstart",
        preventProtectedDownload,
      );
      document.removeEventListener("copy", preventProtectedCopy);
      document.removeEventListener("keydown", preventShortcut);
    };
  }, []);

  const toggleTheme = () => {
    setTheme((currentTheme) =>
      currentTheme === "light" ? "dark" : "light",
    );
  };

  if (isNewsletterPage) {
    return (
      <>
        <SeasonalLayer />
        <Header theme={theme} onToggleTheme={toggleTheme} />
        <Newsletter theme={theme} />
      </>
    );
  }

  if (isEventsPage) {
    return (
      <>
        <SeasonalLayer />
        <Header theme={theme} onToggleTheme={toggleTheme} />
        <Events theme={theme} />
      </>
    );
  }

  if (isCorePage) {
    return (
      <>
        <SeasonalLayer />
        <Header theme={theme} onToggleTheme={toggleTheme} />
        <Core theme={theme} />
      </>
    );
  }

  if (isSpotlightPage) {
    return (
      <>
        <SeasonalLayer />
        <Header theme={theme} onToggleTheme={toggleTheme} />
        <Spotlight theme={theme} />
      </>
    );
  }

  if (isFounderPage) {
    return (
      <>
        <SeasonalLayer />
        <Header theme={theme} onToggleTheme={toggleTheme} />
        <Founder theme={theme} />
      </>
    );
  }

  return (
    <>
      <SeasonalLayer />
      <Header theme={theme} onToggleTheme={toggleTheme} />
      <main>
        <Hero theme={theme} />
      </main>
      <About theme={theme} />
      <NewsletterCard theme={theme} />
      <Substack theme={theme} />
    </>
  );
}
