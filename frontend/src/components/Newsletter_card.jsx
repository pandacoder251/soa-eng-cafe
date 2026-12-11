import { useEffect, useState } from "react";
import { useApiCollection } from "../utils/api.js";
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
  const isCenter = position === 0;
  const href = newsletter
    ? `/newsletter?issue=${newsletter.id}`
    : "/newsletter";
 
  const content = (
    <>
     
      <span className="newsletter-card-copy">
        
        <strong className="newsletter-card-title">
          {newsletter?.title || "Latest Newsletter"}
        </strong>
        <span className="newsletter-card-action">
          Read More
        </span>
      </span>
    </>
  );

  return isCenter ? (
    <a
      className="newsletter-card newsletter-card-link"
      href={href}
      data-theme={theme}
      aria-label={`Read ${newsletter?.title || "the latest newsletter"}`}
    >
      {content}
    </a>
  ) : (
    <div
      className={`newsletter-card newsletter-carousel-side ${
        position < 0 ? "left" : "right"
      }`}
      data-theme={theme}
      aria-hidden="true"
    >
      {content}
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
      <div className="newsletter-carousel-status" aria-live="polite">
        Loading newsletter issues...
      </div>
    );
  }

  if (error) {
    return (
      <div className="newsletter-carousel-status" role="alert">
        Newsletter issues are unavailable.
      </div>
    );
  }

  if (newsletters.length === 0) {
    return (
      <div className="newsletter-carousel-status">
        No published newsletters yet.
      </div>
    );
  }

  return (
    <section
      className="newsletter-carousel"
      data-theme={theme}
      aria-label="Latest newsletter carousel"
    >
      <header className="newsletter-carousel-header">
        <div>
          <p>SOA English Café library</p>
          <h2>Latest newsletters</h2>
        </div>
        <span>
          {newsletters.length}{" "}
          
        </span>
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
        className="newsletter-carousel-arrow next"
        type="button"
        onClick={next}
        aria-label="Next newsletter"
      >
        ›
      </button>
    </section>
  );
}
