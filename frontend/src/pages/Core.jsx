import { useState } from "react";
import coreDark from "../assets/core_dark.png";
import coreLight from "../assets/core_light.png";
import { useApiCollection } from "../utils/api.js";
import "../style/core.css";

const FILTERS = [
  { id: "all", label: "All" },
  { id: "secretariat", label: "Secretariat" },
  { id: "tech", label: "Tech Team" },
  { id: "other", label: "Core Members" },
];

const SECRETARIAT_ROLES = [
  "Coordinator",
  "Content Executive Lead",
  "Public Relations Executive Lead",
  "Technical Lead",
  "Public Relations Lead",
  "Content Lead",
  "Creative Associate",
  "Campus Representative",
];

const CATEGORY_ORDER = {
  secretariat: 0,
  tech: 1,
  other: 2,
};

function CoreMemberCard({ member }) {
  return (
    <article className="core-member-card">
      <img
        src={member.photo_url}
        alt={`${member.name}, ${member.role}`}
      />
      <div className="core-member-card__content">
        <span className="core-member-card__session">
          {member.session}
        </span>
        <h2>{member.name}</h2>
        <p className="core-member-card__role">{member.role}</p>
        <blockquote>{member.quote}</blockquote>
      </div>
    </article>
  );
}

export default function Core({ theme = "light" }) {
  const [activeFilter, setActiveFilter] = useState("all");
  const backgroundImage =
    theme === "dark" ? coreDark : coreLight;
  const {
    data: members,
    error,
    loading,
  } = useApiCollection(
    activeFilter === "all"
      ? "/core-members/"
      : `/core-members/?category=${activeFilter}`,
  );
  const sortedMembers = [...members].sort((first, second) => {
    if (activeFilter === "all") {
      const categoryDifference =
        CATEGORY_ORDER[first.category] - CATEGORY_ORDER[second.category];

      if (categoryDifference !== 0) {
        return categoryDifference;
      }
    }

    if (activeFilter === "secretariat") {
      const firstRank = SECRETARIAT_ROLES.indexOf(first.role);
      const secondRank = SECRETARIAT_ROLES.indexOf(second.role);
      if (firstRank !== secondRank) {
        return firstRank - secondRank;
      }
    }

    if (
      activeFilter === "all" &&
      first.category === "secretariat"
    ) {
      const firstRank = SECRETARIAT_ROLES.indexOf(first.role);
      const secondRank = SECRETARIAT_ROLES.indexOf(second.role);

      if (firstRank !== secondRank) {
        return firstRank - secondRank;
      }
    }

    return first.name.localeCompare(second.name);
  });

  return (
    <section
      id="core"
      className="core-page"
      data-theme={theme}
      style={{ backgroundImage: `url("${backgroundImage}")` }}
      aria-labelledby="core-heading"
    >
      <div className="core-page__overlay" aria-hidden="true" />
      <div className="core-page__content">
        <h1 id="core-heading">Core Members</h1>
        <p className="core-page__description">
          A community built around confident communication, creative
          expression, and meaningful collaboration.
        </p>

        <div
          className="core-member-filters"
          aria-label="Filter core members"
        >
          {FILTERS.map((filter) => (
            <button
              className="core-member-filter"
              type="button"
              key={filter.id}
              aria-pressed={activeFilter === filter.id}
              onClick={() => setActiveFilter(filter.id)}
            >
              {filter.label}
            </button>
          ))}
        </div>

        <div className="core-member-grid" aria-live="polite">
          {loading && (
            <p className="core-page__status">Loading core members...</p>
          )}
          {error && (
            <p className="core-page__status" role="alert">
              Core members are temporarily unavailable.
            </p>
          )}
          {!loading &&
            !error &&
            sortedMembers.map((member) => (
              <CoreMemberCard key={member.id} member={member} />
            ))}
          {!loading && !error && members.length === 0 && (
            <div className="core-page__status core-page__status--empty">
              <strong>No core members published yet</strong>
              <span>
                Add a Core Member in Django admin to display it here.
              </span>
            </div>
          )}
          {!loading &&
            !error &&
            members.length > 0 &&
            sortedMembers.length === 0 && (
              <div className="core-page__status core-page__status--empty">
                <strong>No members in this category</strong>
              </div>
            )}
        </div>
      </div>
    </section>
  );
}
