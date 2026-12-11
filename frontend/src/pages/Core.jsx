import coreDark from "../assets/core_dark.png";
import coreLight from "../assets/core_light.png";
import { useApiCollection } from "../utils/api.js";
import "../style/core.css";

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
  const backgroundImage =
    theme === "dark" ? coreDark : coreLight;
  const {
    data: members,
    error,
    loading,
  } = useApiCollection("/core-members/");
  const sortedMembers = [...members].sort((first, second) =>
    first.name.localeCompare(second.name),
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
        <p className="core-page__eyebrow">SOA English Café</p>
        <h1 id="core-heading">Our Core</h1>
        <p className="core-page__description">
          A community built around confident communication, creative
          expression, and meaningful collaboration.
        </p>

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
        </div>
      </div>
    </section>
  );
}
