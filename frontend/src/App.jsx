import { useEffect, useState } from "react";
import Header from "./components/Header.jsx";
import Hero from "./components/Hero.jsx";
import About from "./components/About.jsx";
import Substack from "./components/Substack.jsx";
import Events from "./pages/Event.jsx";
import NewsletterCard from "./components/Newsletter_card.jsx";
import Newsletter from "./pages/Newsletter.jsx";
import Core from "./pages/Core.jsx";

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
        <Header theme={theme} onToggleTheme={toggleTheme} />
        <Newsletter theme={theme} />
      </>
    );
  }

  if (isEventsPage) {
    return (
      <>
        <Header theme={theme} onToggleTheme={toggleTheme} />
        <Events theme={theme} />
      </>
    );
  }

  if (isCorePage) {
    return (
      <>
        <Header theme={theme} onToggleTheme={toggleTheme} />
        <Core theme={theme} />
      </>
    );
  }

  return (
    <>
      <Header theme={theme} onToggleTheme={toggleTheme} />
      <main>
        <Hero theme={theme} />
      </main>
      <About theme={theme} />
      <div className="newsletter-card-section">
        <NewsletterCard theme={theme} />
      </div>
      <Substack theme={theme} />
    </>
  );
}
