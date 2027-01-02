import { lazy, Suspense, useMemo, useState } from "react";
import { useApiCollection } from "../utils/api.js";
import { Skeleton } from "../components/Skeleton.jsx";
import "../style/newsletter.css";

const ProtectedPdfViewer = lazy(
  () => import("../components/ProtectedPdfViewer.jsx"),
);

export default function Newsletter({ theme }) {
  const {
    data: newsletters,
    error,
    loading,
  } = useApiCollection("/newsletters/");

  const [selectedNewsletterId, setSelectedNewsletterId] = useState(() => {
    const params = new URLSearchParams(window.location.search);
    return Number(params.get("issue") || params.get("publication"));
  });

  const selectedNewsletter = useMemo(() => {
    return (
      newsletters.find(
        (newsletter) => newsletter.id === selectedNewsletterId,
      ) ?? newsletters[0]
    );
  }, [newsletters, selectedNewsletterId]);

  function changeNewsletter(offset) {
    const selectedIndex = newsletters.findIndex(
      (newsletter) => newsletter.id === selectedNewsletter.id,
    );
    const nextIndex =
      (selectedIndex + offset + newsletters.length) %
      newsletters.length;

    setSelectedNewsletterId(newsletters[nextIndex].id);
  }

  return (
    <section
      id="newsletter"
      className="newsletter-page"
      data-theme={theme}
      aria-labelledby="newsletter-heading"
    >
      <header className="newsletter-header">
        <div>
          <h1 id="newsletter-heading" data-theme={theme}>
            Newsletter Archive
          </h1>
        </div>
      </header>

      {loading && (
        <div className="newsletter-reader newsletter-reader--skeleton" aria-hidden="true">
          <Skeleton className="newsletter-skeleton__title" />
          <Skeleton className="newsletter-skeleton__book" />
        </div>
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
              <div className="newsletter-reader-navigation">
                <button
                  className="newsletter-reader-arrow"
                  type="button"
                  onClick={() => changeNewsletter(-1)}
                  aria-label="Previous newsletter"
                >
                  ‹
                </button>
                <button
                  className="newsletter-reader-arrow"
                  type="button"
                  onClick={() => changeNewsletter(1)}
                  aria-label="Next newsletter"
                >
                  ›
                </button>
              </div>
            </header>

            <div className="newsletter-book">
              <Suspense
                fallback={
                  <p className="protected-pdf-status">Preparing PDF viewer…</p>
                }
              >
                <ProtectedPdfViewer
                  key={selectedNewsletter.id}
                  src={selectedNewsletter.read_url}
                  title={selectedNewsletter.title}
                />
              </Suspense>
            </div>
          </article>
        </div>
      )}
    </section>
  );
}
