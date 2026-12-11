import { useMemo } from "react";
import { useApiCollection } from "../utils/api.js";
import "../style/newsletter.css";

function getPdfViewerUrl(pdfUrl) {
  return `${pdfUrl}#toolbar=0&navpanes=0&scrollbar=0&view=FitH`;
}

export default function Newsletter({ theme }) {
  const {
    data: newsletters,
    error,
    loading,
  } = useApiCollection("/newsletters/");

  const selectedNewsletter = useMemo(() => {
    const issueParam = Number(
      new URLSearchParams(window.location.search).get("issue"),
    );

    return (
      newsletters.find(
        (newsletter) => newsletter.id === issueParam,
      ) ?? newsletters[0]
    );
  }, [newsletters]);

  return (
    <section
      id="newsletter"
      className="newsletter-page"
      data-theme={theme}
      aria-labelledby="newsletter-heading"
    >
      <header className="newsletter-header">
        <div>
          <p className="newsletter-eyebrow">SOA English Café library</p>
          <h1 id="newsletter-heading" data-theme={theme}>
            Newsletter Archive
          </h1>
        </div>
        <p className="newsletter-header-description">
          Read the selected publication directly in the interactive
          ebook viewer.
        </p>
      </header>

      {loading && (
        <p className="newsletter-status" aria-live="polite">
          Loading newsletter issues...
        </p>
      )}

      {error && (
        <p className="newsletter-status newsletter-error" role="alert">
          {error}
        </p>
      )}

      {!loading && !error && newsletters.length === 0 && (
        <p className="newsletter-status">
          No published newsletters are available yet.
        </p>
      )}

      {newsletters.length > 0 && selectedNewsletter && (
        <div className="newsletter-layout">
          <article className="newsletter-reader">
            <header className="newsletter-reader-header">
              <h2>{selectedNewsletter.title}</h2>
              <time dateTime={selectedNewsletter.issue_date}>
                {new Date(
                  `${selectedNewsletter.issue_date}T00:00:00`,
                ).toLocaleDateString(undefined, {
                  year: "numeric",
                  month: "long",
                  day: "numeric",
                })}
              </time>
            </header>

            <div className="newsletter-book">
              <iframe
                key={selectedNewsletter.id}
                src={getPdfViewerUrl(selectedNewsletter.read_url)}
                title={`${selectedNewsletter.title} PDF`}
                loading="lazy"
              />
            </div>
          </article>
        </div>
      )}
    </section>
  );
}
