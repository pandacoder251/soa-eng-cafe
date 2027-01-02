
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
