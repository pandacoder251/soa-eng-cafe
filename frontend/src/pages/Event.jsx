import { useMemo, useState } from "react";
import { useApiCollection } from "../utils/api.js";
import eventDark from "../assets/event_dark.webp";
import eventLight from "../assets/event_light.webp";
import podcastFallback from "../assets/newsletter_card_light.webp";
import { Skeleton, SkeletonCards } from "../components/Skeleton.jsx";
import "../style/event.css";

const filters = [
  { key: "all", label: "All Events" },
  { key: "flagged", label: "Flagged Events" },
  { key: "internals", label: "Internals" },
  { key: "special", label: "Special" },
  { key: "podcasts", label: "Podcasts" },
];

const categoryLabels = {
  flagged: "Flagged Event",
  internals: "Internal",
  special: "Special",
  podcasts: "Podcast",
};

function formatDate(dateString) {
  if (!dateString) {
    return "Date TBA";
  }

  return new Date(dateString).toLocaleDateString(undefined, {
    year: "numeric",
    month: "long",
    day: "numeric",
  });
}

function formatDay(dateString) {
  if (!dateString) {
    return "—";
  }

  return new Date(`${dateString}T00:00:00`).toLocaleDateString(
    undefined,
    { day: "2-digit" },
  );
}

function formatMonth(dateString) {
  if (!dateString) {
    return "TBA";
  }

  return new Date(`${dateString}T00:00:00`).toLocaleDateString(
    undefined,
    { month: "short" },
  );
}

function PodcastCard({ podcast }) {
  const [imageLoaded, setImageLoaded] = useState(false);

  return (
    <a
      className="podcast-card"
      href={podcast.playlist_url}
      target="_blank"
      rel="noreferrer"
    >
      <div className="podcast-card__image">
        {!imageLoaded && <Skeleton className="podcast-card__skeleton" />}
        <img
          src={podcast.thumbnail_url || podcastFallback}
          alt={`${podcast.title} playlist thumbnail`}
          loading="lazy"
          onLoad={() => setImageLoaded(true)}
          onError={(event) => {
            if (event.currentTarget.src !== podcastFallback) {
              event.currentTarget.src = podcastFallback;
            }
          }}
        />
      </div>
      <div className="podcast-card__content">
        <span className="podcast-card__category">Podcast</span>
        <h2>{podcast.title}</h2>
        <strong>Open playlist →</strong>
      </div>
    </a>
  );
}

function EventStatus({ event }) {
  if (event.status === "live") {
    return "LIVE NOW";
  }

  if (event.status === "upcoming") {
    return "COMING SOON";
  }

  return "RECENT EVENT";
}

export default function Events({ theme }) {
  const [activeFilter, setActiveFilter] = useState("all");
  const backgroundImage =
    theme === "dark" ? eventDark : eventLight;
  const {
    data: events,
    error,
    loading,
  } = useApiCollection("/events/");
  const {
    data: podcasts,
    error: podcastsError,
    loading: podcastsLoading,
  } = useApiCollection("/podcasts/");

  const featuredEvent = useMemo(() => {
    return (
      events.find((event) => event.status === "live") ??
      events.find((event) => event.status === "upcoming") ??
      events.find((event) => event.status === "recent") ??
      null
    );
  }, [events]);

  const visibleEvents = useMemo(() => {
    if (activeFilter === "all") {
      return events;
    }

    return events.filter(
      (event) => event.category === activeFilter,
    );
  }, [activeFilter, events]);

  return (
    <section
      id="events"
      className="events-page"
      data-theme={theme}
      style={{ backgroundImage: `url("${backgroundImage}")` }}
      aria-labelledby="events-heading"
    >
      <div
        className="events-page__ambient events-page__ambient--radial"
        aria-hidden="true"
      />
      <div
        className="events-page__ambient events-page__ambient--accent"
        aria-hidden="true"
      />

      <header className="events-page__hero">
        <div className="events-page__hero-card">
          <div className="events-page__hero-badge">
            <span className="events-page__dot" />
            {featuredEvent ? (
              <EventStatus event={featuredEvent} />
            ) : (
              "EVENTS"
            )}
          </div>

          <h1 id="events-heading">
            {featuredEvent?.title || "SOA English Café Events"}
          </h1>

          <div className="events-page__hero-copy">
            <p>
              {featuredEvent?.description ||
                "Published events will appear here automatically."}
            </p>
          </div>
        </div>

      </header>

      <div className="events-page__schedule-shell" id="agenda">
       
        <div className="events-page__schedule-panel">
          <div className="events-page__filters">
            <div className="events-page__filter-list">
              {filters.map((filter) => (
                <button
                  key={filter.key}
                  type="button"
                  className={
                    activeFilter === filter.key
                      ? "events-page__filter events-page__filter--active"
                      : "events-page__filter"
                  }
                  onClick={() => setActiveFilter(filter.key)}
                  aria-pressed={activeFilter === filter.key}
                >
                  {filter.label}
                </button>
              ))}
            </div>
          </div>

          {loading && activeFilter !== "podcasts" && (
            <SkeletonCards count={3} />
          )}

          {error && activeFilter !== "podcasts" && (
            <p className="events-page__status" role="alert">
              Events are temporarily unavailable.
            </p>
          )}

          {!loading && !error && activeFilter !== "podcasts" && visibleEvents.length === 0 && (
            <p className="events-page__status">
              No published events match this filter.
            </p>
          )}

          {activeFilter === "podcasts" && podcastsLoading && (
            <SkeletonCards count={3} className="podcast-list" />
          )}
          {activeFilter === "podcasts" && podcastsError && (
            <p className="events-page__status" role="alert">Podcasts are temporarily unavailable.</p>
          )}
          {activeFilter === "podcasts" && !podcastsLoading && !podcastsError && podcasts.length === 0 && (
            <p className="events-page__status">No published podcasts available.</p>
          )}
          {activeFilter === "podcasts" && !podcastsLoading && !podcastsError && (
            <div className="podcast-list">
              {podcasts.map((podcast) => (
                <PodcastCard podcast={podcast} key={podcast.id} />
              ))}
            </div>
          )}

          {activeFilter !== "podcasts" && <div className="events-page__items">
            {visibleEvents.map((event) => {
              return (
                <article
                  key={event.id}
                  className="events-page__item"
                  data-status={event.status}
                >
                  {event.photo_url && (
                    <img
                      className="events-page__item-image"
                      src={event.photo_url}
                      alt=""
                      loading="lazy"
                    />
                  )}
                  <div className="events-page__date-block">
                    <div className="events-page__date-box">
                      <span>
                        {formatMonth(event.start_date)}
                      </span>
                      <strong>
                        {formatDay(event.start_date)}
                      </strong>
                    </div>

                    <div
                      className="events-page__date-divider"
                      aria-hidden="true"
                    />

                    <div className="events-page__details">
                      <div className="events-page__heading-row">
                        <span className="events-page__weekday">
                          <EventStatus event={event} />
                        </span>
                        <span className="events-page__tag">
                          {categoryLabels[event.category] ??
                            event.category}
                        </span>
                      </div>
                      <h2>{event.title}</h2>
                      <p>{event.description}</p>
                    </div>
                  </div>

                </article>
              );
            })}
          </div>}
        </div>
      </div>
    </section>
  );
}
