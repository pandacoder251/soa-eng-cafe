import spotlightDark from "../assets/spotlight_dark.webp";
import spotlightLight from "../assets/spotlight_light.webp";
import { useApiCollection } from "../utils/api.js";
import { SkeletonCards } from "../components/Skeleton.jsx";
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

        {loading && <SkeletonCards count={3} />}
        {error && (
          <span className="spotlight-page__status" role="alert">
            Spotlight is unavailable.
          </span>
        )}

        {!loading && !error && spotlights.length === 0 && (
          <div className="spotlight-grid">
            <article className="spotlight-card spotlight-card--upcoming">
              <div className="spotlight-card__content">
                <h2>Upcoming</h2>
              </div>
            </article>
          </div>
        )}

        <div className="spotlight-grid">
          {spotlights.map((item) => {
            const unavailable = !item.photo_url || (!item.name?.trim() && !item.achievement?.trim());
            if (unavailable) {
              return (
                <article className="spotlight-card spotlight-card--upcoming" key={item.id}>
                  <div className="spotlight-card__content"><h2>Upcoming</h2></div>
                </article>
              );
            }
            return (
              <article className="spotlight-card" key={item.id}>
                <img
                  src={item.photo_url}
                  alt={`${item.name}, ${item.achievement}`}
                  loading="lazy"
                  decoding="async"
                />
                <div className="spotlight-card__content">
                  <h2>{item.name}</h2>
                  <p>{item.achievement}</p>
                </div>
              </article>
            );
          })}
        </div>
      </div>
    </section>
  );
}
