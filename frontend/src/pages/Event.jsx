import { useMemo, useState } from "react";
import { useApiCollection } from "../utils/api.js";
import eventDark from "../assets/event_dark.png";
import eventLight from "../assets/event_light.png";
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
  return new Date(dateString).toLocaleDateString(undefined, {
    year: "numeric",
    month: "long",
    day: "numeric",
  });
}

function formatTime(dateString) {
  return new Date(dateString).toLocaleTimeString(undefined, {
    hour: "numeric",
    minute: "2-digit",
  });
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

        <aside className="events-page__next-event">
          <div className="events-page__next-event-date">
            <span>
              {featuredEvent ? (
                <EventStatus event={featuredEvent} />
              ) : (
                "EVENTS"
              )}
            </span>
            <strong>
              {featuredEvent
                ? new Date(featuredEvent.start_at).toLocaleDateString(
                    undefined,
                    { day: "2-digit" },
                  )
                : "—"}
            </strong>
          </div>

          <div className="events-page__next-event-copy">
            <span>{featuredEvent?.title || "No event published"}</span>
            <p>{featuredEvent?.location || "SOA English Café"}</p>
            <small>
              <span className="events-page__clock" aria-hidden="true" />
              {featuredEvent
                ? `${formatDate(featuredEvent.start_at)} • ${formatTime(featuredEvent.start_at)}`
                : "Check back for updates"}
            </small>
          </div>
        </aside>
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

          {loading && (
            <p className="events-page__status" aria-live="polite">
              Loading events...
            </p>
          )}

          {error && (
            <p className="events-page__status" role="alert">
              Events are temporarily unavailable.
            </p>
          )}

          {!loading && !error && visibleEvents.length === 0 && (
            <p className="events-page__status">
              No published events match this filter.
            </p>
          )}

          <div className="events-page__items">
            {visibleEvents.map((event) => {
              const eventDate = new Date(event.start_at);

              return (
                <article
                  key={event.id}
                  className="events-page__item"
                  data-status={event.status}
                >
                  <div className="events-page__date-block">
                    <div className="events-page__date-box">
                      <span>
                        {eventDate.toLocaleDateString(undefined, {
                          month: "short",
                        })}
                      </span>
                      <strong>
                        {eventDate.toLocaleDateString(undefined, {
                          day: "2-digit",
                        })}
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

                  <div className="events-page__meta">
                    <div className="events-page__time-pill">
                      <span
                        className="events-page__clock"
                        aria-hidden="true"
                      />
                      <span>{formatTime(event.start_at)}</span>
                    </div>
                  </div>
                </article>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
}
