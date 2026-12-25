import { useState } from "react";
import coreDark from "../assets/core_dark.png";
import coreLight from "../assets/core_light.png";
import { useApiCollection } from "../utils/api.js";
import "../style/core.css";

const assetModules = import.meta.glob("../assets/*", {
  eager: true,
  query: "?url",
  import: "default",
});

const normalizeAssetName = (value) =>
  value
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]/g, "");

const imageAssets = Object.fromEntries(
  Object.entries(assetModules)
    .filter(([path]) => /\.(jpe?g|png|webp)$/i.test(path))
    .map(([path, url]) => {
      const filename = path.split("/").pop().replace(/\.[^.]+$/, "");
      return [normalizeAssetName(filename), url];
    }),
);

const blankProfile =
  imageAssets[normalizeAssetName("blank_profile")];

function getMemberPhoto(name) {
  const normalizedName = normalizeAssetName(name);
  const exact = imageAssets[normalizedName];
  if (exact) return exact;

  const match = Object.entries(imageAssets).find(
    ([assetName]) =>
      assetName.startsWith(normalizedName) ||
      normalizedName.startsWith(assetName),
  );
  return match?.[1] || blankProfile;
}

function CoreMemberCard({ member, categoryName }) {
  return (
    <article className="core-member-card">
      <img
        src={getMemberPhoto(member.name)}
        alt={`${member.name}, ${member.role}`}
      />
      <div className="core-member-card__content">
        <span className="core-member-card__session">
          {categoryName}
        </span>
        <h2>{member.name}</h2>
        <p className="core-member-card__role">{member.role}</p>
        {member.quote && (
          <blockquote>
            {member.quote}
            {member.quote_author && <cite> — {member.quote_author}</cite>}
          </blockquote>
        )}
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
  const visibleMembers = visibleCategories.flatMap((category) =>
    category.members.map((member) => ({
      ...member,
      categoryName: category.name,
    })),
  );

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
