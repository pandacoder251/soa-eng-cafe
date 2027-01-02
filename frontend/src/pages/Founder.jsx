
import { useState } from "react";
import founderLight from "../assets/founder_light.webp";
import founderDark from "../assets/founder_dark.webp";
import { useApiCollection } from "../utils/api.js";
import { Skeleton, SkeletonCards } from "../components/Skeleton.jsx";
import "../style/founder.css";

function FounderCard({ founder }) {
  const [imageLoaded, setImageLoaded] = useState(false);

  return (
    <article className="founder-card">
      {!imageLoaded && <Skeleton className="founder-card__image-skeleton" />}
      {founder.photo_url && (
        <img
          src={founder.photo_url}
          alt={`Portrait of ${founder.name}`}
          loading="lazy"
          decoding="async"
          onLoad={() => setImageLoaded(true)}
        />
      )}
      <div className="founder-card__content">
        <h2>{founder.name}</h2>
      </div>
    </article>
  );
}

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
        <h1 id="founder-heading">Site Founder</h1>

        <p className="founder-page__eyebrow">
          The People Behind the Platform
        </p>
      </div>

      <div className="founder-page__content">
        {loading && <SkeletonCards count={2} />}

        {!loading && error && (
          <div
            className="founder-page__status founder-page__status--error"
            role="alert"
          >
            <p>Unable to load site founder profiles at the moment.</p>
            <span>Please try again later.</span>
          </div>
        )}

        {!loading && !error && !hasFounders && (
          <div className="founder-page__status">
            <p>No site founder profiles have been published yet.</p>
          </div>
        )}

        {!loading && !error && hasFounders && (
          <div className="founder-grid">
            {founders.map((founder) => (
              <FounderCard founder={founder} key={founder.id} />
            ))}
          </div>
        )}
      </div>
    </section>
  );
}
