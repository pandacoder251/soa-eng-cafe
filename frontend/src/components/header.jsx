import logoUrl from '../assets/logo.png'
import '../style/header.css'

export function Header() {
  return `
    <header>
      <div class="head">
        <div class="logo">
          <a href="index.html">
            <img src="${logoUrl}" alt="SOA English Café">
          </a>
        </div>

        <nav class="nav" aria-label="Main navigation">
          <ul>
            <li><a href="index.html">Newsletter</a></li>
            <li><a href="about.html">Founder</a></li>
            <li><a href="contact.html">Core</a></li>
            <li><a href="index.html">Events</a></li>
            <li><a href="about.html">Spotlight</a></li>
          </ul>
        </nav>
      </div>
    </header>
  `
}