import { useEffect, useState } from "react";
import { useApiCollection } from "../utils/api.js";
import newsletterCardDark from "../assets/newsletter_card_dark.webp";
import newsletterCardLight from "../assets/newsletter_card_light.webp";
import "../style/newsletter.css";

function formatIssueDate(issueDate) {
  if (!issueDate) {
    return "Latest issue";
  }

  return new Date(`${issueDate}T00:00:00`).toLocaleDateString(undefined, {
    year: "numeric",
    month: "long",
  });
}

function MagazineCard({ newsletter, position, theme }) {
  const [touchFlipped, setTouchFlipped] = useState(false);
  const isCenter = position === 0;
  const href = newsletter
    ? `/newsletter?issue=${newsletter.id}`
    : "/newsletter";
 
  const front = (
    <>
      {newsletter?.thumbnail_url && (
        <div className="newsletter-card-preview">
          <img
            src={newsletter.thumbnail_url}
            alt={`First page preview of ${newsletter.title}`}
            loading="lazy"
            decoding="async"
          />
        </div>
      )}
    </>
  );

  const back = (
    <div className="newsletter-card-back">
      <strong className="newsletter-card-back__read">{newsletter?.title || "Title"}</strong>
      <div className="newsletter-card-back__details">
        <p>{newsletter?.issue_date ? formatIssueDate(newsletter.issue_date) : "Date upcoming"}</p>
        <strong>Open newsletter →</strong>
      </div>
    </div>
  );

  return isCenter ? (
    <a
      href={href}
      data-theme={theme}
      aria-label={`Read ${newsletter?.title || "the latest newsletter"}`}
      className={`newsletter-card newsletter-card-link newsletter-card-flip${touchFlipped ? " newsletter-card-flip--touch" : ""}`}
      onTouchStart={() => setTouchFlipped((flipped) => !flipped)}
      onClick={(event) => {
        if (touchFlipped) {
          event.preventDefault();
          setTouchFlipped(false);
        }
      }}
    >
      <div className="newsletter-card-flip__inner">
        <div className="newsletter-card-flip__front">{front}</div>
        <div className="newsletter-card-flip__back">{back}</div>
      </div>
    </a>
  ) : (
    <div
      className={`newsletter-card newsletter-carousel-side ${
        position < 0 ? "left" : "right"
      }`}
      data-theme={theme}
      aria-hidden="true"
    >
      {front}
    </div>
  );
}

export default function NewsletterCard({ theme = "light" }) {
  const {
    data: newsletters,
    error,
    loading,
  } = useApiCollection("/newsletters/");
  const [active, setActive] = useState(0);
  const backgroundImage =
    theme === "dark"
      ? newsletterCardDark
      : newsletterCardLight;

  useEffect(() => {
    setActive((current) =>
      newsletters.length === 0
        ? 0
        : Math.min(current, newsletters.length - 1),
    );
  }, [newsletters.length]);

  const previous = () => {
    if (newsletters.length > 0) {
      setActive(
        (current) =>
          (current - 1 + newsletters.length) % newsletters.length,
      );
    }
  };

  const next = () => {
    if (newsletters.length > 0) {
      setActive((current) => (current + 1) % newsletters.length);
    }
  };

  if (loading) {
    return (
      <section
        className="newsletter-card-section"
        data-theme={theme}
        style={{ backgroundImage: `url("${backgroundImage}")` }}
      >
        <div className="newsletter-carousel-status" aria-live="polite">
          Loading newsletter issues...
        </div>
      </section>
    );
  }

  if (error) {
    return (
      <section
        className="newsletter-card-section"
        data-theme={theme}
        style={{ backgroundImage: `url("${backgroundImage}")` }}
      >
        <div className="newsletter-carousel-status" role="alert">
          Newsletter issues are unavailable.
        </div>
      </section>
    );
  }

 if (newsletters.length === 0) {
  return (
    <section
      className="newsletter-card-section"
      data-theme={theme}
      style={{ backgroundImage: `url("${backgroundImage}")` }}
    >
      <div className="newsletter-carousel-status">
        No published newsletters yet.
      </div>
    </section>
  );
}

return (
  <section
    className="newsletter-card-section"
    data-theme={theme}
    style={{ backgroundImage: `url("${backgroundImage}")` }}
    aria-label="Latest newsletter carousel"
  >
    <div className="newsletter-carousel">
      <header className="newsletter-carousel-header">
        <div>
          <h2>Latest Newsletters</h2>
        </div>
      </header>

      <button
        className="newsletter-carousel-arrow previous"
        type="button"
        onClick={previous}
        aria-label="Previous newsletter"
      >
        ‹
      </button>

      <div className="newsletter-carousel-track">
        {[-1, 0, 1].map((position) => {
          const index =
            (active + position + newsletters.length) %
            newsletters.length;

          const newsletter = newsletters[index];

          return (
            <MagazineCard
              key={`${newsletter.id}-${position}`}
              newsletter={newsletter}
              position={position}
              theme={theme}
            />
          );
        })}
      </div>

 

        <button
          className="newsletter-carousel-arrow previous"
          type="button"
          onClick={previous}
          aria-label="Previous newsletter"
        >
          ‹
        </button>

        
        <button
          className="newsletter-carousel-arrow next"
          type="button"
          onClick={next}
          aria-label="Next newsletter"
        >
          ›
        </button>
      </div>
    </section>
  );
}
