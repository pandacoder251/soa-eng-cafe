import { useState } from "react";
import coreDark from "../assets/core_dark.webp";
import coreLight from "../assets/core_light.webp";
import { useApiCollection } from "../utils/api.js";
import { SkeletonCards } from "../components/Skeleton.jsx";
import "../style/core.css";

function CoreMemberCard({ member, categoryName }) {
  return (
    <article className="core-member-card">
      {member.photo_url && (
        <img
          src={member.photo_url}
          alt={`${member.name}, ${member.role}`}
          loading="lazy"
          decoding="async"
        />
      )}
      <div className="core-member-card__content">
        <span className="core-member-card__session">
          {categoryName}
        </span>
        <h2>{member.name}</h2>
        <p className="core-member-card__role">{member.role}</p>
        <blockquote>
          {member.quote?.trim() || "Upcoming"}
        </blockquote>
      </div>
    </article>
  );
}

export default function Core({ theme = "light" }) {
  const [activeFilter, setActiveFilter] = useState("all");
  const backgroundImage =
    theme === "dark" ? coreDark : coreLight;
  const {
    data: categories,
    error,
    loading,
  } = useApiCollection("/team/");
  const filters = [
    { id: "all", label: "All" },
    ...categories.map((category) => ({
      id: String(category.id),
      label: category.name,
    })),
  ];
  const visibleCategories =
    activeFilter === "all"
      ? categories
      : categories.filter(
          (category) => String(category.id) === activeFilter,
        );
  const visibleMembers = visibleCategories.flatMap((category) => {
    const members = [...category.members];
    if (category.name === "Core Member") {
      members.sort((a, b) =>
        a.name.localeCompare(b.name, undefined, { sensitivity: "base" }),
      );
    }
    return members.map((member) => ({
      ...member,
      categoryName: category.name,
    }));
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
          {filters.map((filter) => (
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
          {loading && <SkeletonCards count={6} />}
          {error && (
            <p className="core-page__status" role="alert">
              Core members are temporarily unavailable.
            </p>
          )}
          {!loading &&
            !error &&
            visibleMembers.map((member) => (
              <CoreMemberCard
                key={`${member.categoryName}-${member.id}`}
                member={member}
                categoryName={member.categoryName}
              />
            ))}
          {!loading && !error && categories.length === 0 && (
            <div className="core-page__status core-page__status--empty">
              <strong>No team members published yet</strong>
              <span>
                Add a Team Member in Django admin to display it here.
              </span>
            </div>
          )}
          {!loading &&
            !error &&
            categories.length > 0 &&
            visibleMembers.length === 0 && (
              <div className="core-page__status core-page__status--empty">
                <strong>No members in this category</strong>
              </div>
            )}
        </div>
      </div>
    </section>
  );
}
