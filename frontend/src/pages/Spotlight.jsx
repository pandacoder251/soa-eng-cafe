import spotlightDark from "../assets/spotlight_dark.png";
import spotlightLight from "../assets/spotlight_light.png";
import { useApiCollection } from "../utils/api.js";
import "../style/sportlight.css";

export default function Spotlight({ theme = "light" }) {
  const backgroundImage =
    theme === "dark" ? spotlightDark : spotlightLight;
  const {
    data: spotlights,
    error,
    loading,
  } = useApiCollection("/spotlights/");

  return (
    <section
      id="spotlight"
      className="spotlight-page"
      data-theme={theme}
      style={{ backgroundImage: `url("${backgroundImage}")` }}
      aria-labelledby="spotlight-heading"
    >
      <div className="spotlight-page__overlay" aria-hidden="true" />
      <div className="spotlight-page__content">
        <h1 id="spotlight-heading">Spotlight</h1>

        {loading && (
          <span className="spotlight-page__status">
            Loading spotlight...
          </span>
        )}
        {error && (
          <span className="spotlight-page__status" role="alert">
            Spotlight is unavailable.
          </span>
        )}

        {!loading && !error && spotlights.length === 0 && (
          <span className="spotlight-page__status">
            No spotlight has been published.
          </span>
        )}

        <div className="spotlight-grid">
          {spotlights.map((item) => (
            <article className="spotlight-card" key={item.id}>
              <img
                src={item.photo_url}
                alt={`${item.name}, ${item.achievement}`}
              />
              <div className="spotlight-card__content">
                <h2>{item.name}</h2>
                <p>{item.achievement}</p>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
