
import { useState } from "react";
import { Moon, Sun, Menu, X } from "lucide-react";
import darkThemeLogo from "../assets/dark_theme.png";
import lightThemeLogo from "../assets/light_logo.png";
import "../style/header.css";

export default function Header({ theme, onToggleTheme }) {
  const [menuOpen, setMenuOpen] = useState(false);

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
          className={`nav ${menuOpen ? "active" : ""}`}
          aria-label="Main navigation"
        >
          <ul>
            <li><a href="#newsletter" onClick={() => setMenuOpen(false)}>Newsletter</a></li>
            <li><a href="#founder" onClick={() => setMenuOpen(false)}>Founder</a></li>
            <li><a href="#core" onClick={() => setMenuOpen(false)}>Core</a></li>
            <li><a href="#events" onClick={() => setMenuOpen(false)}>Events</a></li>
            <li><a href="#spotlight" onClick={() => setMenuOpen(false)}>Spotlight</a></li>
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
          >
            {menuOpen ? <X size={25} /> : <Menu size={25} />}
          </button>

        </div>
      </div>
    </header>
  );
}