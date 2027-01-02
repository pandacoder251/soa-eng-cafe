
import { useEffect, useState } from "react";
import { Moon, Sun, Menu, X } from "lucide-react";
import darkThemeLogo from "../assets/dark_theme.png";
import lightThemeLogo from "../assets/light_logo.png";
import "../style/header.css";

export default function Header({ theme, onToggleTheme }) {
  const [menuOpen, setMenuOpen] = useState(false);

  useEffect(() => {
    const closeOnEscape = (event) => {
      if (event.key === "Escape") {
        setMenuOpen(false);
      }
    };

    document.addEventListener("keydown", closeOnEscape);
    return () => document.removeEventListener("keydown", closeOnEscape);
  }, []);

  return (
    <header>
      <div className="head">

         {/* Logo */}
        <div className="logo">
          <a href="/">
            {theme === "dark" ? (
              <img src={darkThemeLogo} alt="SOA English Café" />
            ) : (
              <img
                className="light-logo"
                src={lightThemeLogo}
                alt="SOA English Café"
              />
            )}
          </a>
        </div>


        {/* Navigation */}
        <nav
          id="primary-navigation"
          className={`nav ${menuOpen ? "active" : ""}`}
          aria-label="Main navigation"
        >
          <ul>
            <li><a href="/newsletter" onClick={() => setMenuOpen(false)}>Newsletter</a></li>
            <li><a href="/founder" onClick={() => setMenuOpen(false)}>Site Founder</a></li>
            <li><a href="/core" onClick={() => setMenuOpen(false)}>Core Member</a></li>
            <li><a href="/events" onClick={() => setMenuOpen(false)}>Events</a></li>
            <li><a href="/spotlight" onClick={() => setMenuOpen(false)}>Spotlight</a></li>
          </ul>
        </nav>

        {/* Header Actions */}
        <div className="header-actions">

          {/* Theme Toggle */}
          <button
            id="theme-toggle"
            type="button"
            onClick={onToggleTheme}
            aria-label="Toggle theme"
          >
            {theme === "light" ? <Moon size={23} /> : <Sun size={23} />}
          </button>

          {/* Mobile Menu */}
          <button
            id="menu-toggle"
            type="button"
            onClick={() => setMenuOpen(!menuOpen)}
            aria-label={menuOpen ? "Close navigation" : "Open navigation"}
            aria-expanded={menuOpen}
            aria-controls="primary-navigation"
          >
            {menuOpen ? <X size={25} /> : <Menu size={25} />}
          </button>

        </div>
      </div>
    </header>
  );
}