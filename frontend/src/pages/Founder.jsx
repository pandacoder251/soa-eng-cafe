
import founderLight from "../assets/founder_light.png";
import founderDark from "../assets/founder_dark.png";
import { useApiCollection } from "../utils/api.js";
import "../style/founder.css";

export default function Founder({ theme = "light" }) {
  const {
    data: founders = [],
    error,
    loading,
  } = useApiCollection("/founders/");

  const hasFounders = Array.isArray(founders) && founders.length > 0;

  const backgroundImage =
    theme === "dark" ? founderDark : founderLight;

  return (
    <section
      id="founder"
      className="founder-page"
      data-theme={theme}
      style={{ backgroundImage: `url("${backgroundImage}")` }}
      aria-labelledby="founder-heading"
    >
      <div
        className="founder-page__overlay"
        aria-hidden="true"
      />

      <div className="founder-page__heading">
        <h1 id="founder-heading">Founders</h1>

        <p className="founder-page__eyebrow">
          The People Behind the Platform
        </p>
      </div>

      <div className="founder-page__content">
        {loading && (
          <div
            className="founder-page__status"
            role="status"
            aria-live="polite"
          >
            <span className="founder-page__loader" />
            <p>Loading founders...</p>
          </div>
        )}

        {!loading && error && (
          <div
            className="founder-page__status founder-page__status--error"
            role="alert"
          >
            <p>Unable to load founders at the moment.</p>
            <span>Please try again later.</span>
          </div>
        )}

        {!loading && !error && !hasFounders && (
          <div className="founder-page__status">
            <p>No founders have been published yet.</p>
          </div>
        )}

        {!loading && !error && hasFounders && (
          <div className="founder-grid">
            {founders.map((founder) => (
              <article
                className="founder-card"
                key={founder.id}
              >
                <img
                  src={founder.photo_url}
                  alt={`Portrait of ${founder.name}`}
                  loading="lazy"
                  decoding="async"
                />

                <div className="founder-card__content">
                  <h2>{founder.name}</h2>

                  <p className="founder-card__role">
                    {founder.role}
                  </p>

                  {founder.quote && (
                    <blockquote>
                      {founder.quote}
                    </blockquote>
                  )}
                </div>
              </article>
            ))}
          </div>
        )}
      </div>
    </section>
  );
}
