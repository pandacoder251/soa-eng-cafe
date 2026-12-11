
import "../style/about.css";
import aboutDarkTheme from "../assets/about_dark_theme.png";
import aboutLightTheme from "../assets/about_light.png";
import { useApiCollection } from "../utils/api.js";

function ProfileCard({ profile }) {
  return (
    <article className="about-profile">
      <img
        src={profile.photo_url}
        alt={`${profile.name}, ${profile.role}`}
      />
      <div className="about-profile-copy">
        <h3>{profile.name}</h3>
        <p className="about-profile-role">{profile.role}</p>
        <blockquote>{profile.quote}</blockquote>
      </div>
    </article>
  );
}

function About({ theme }) {
  const aboutImage =
    theme === "dark" ? aboutDarkTheme : aboutLightTheme;
  const {
    data: founders,
    error: founderError,
    loading: founderLoading,
  } = useApiCollection("/founders/");
  const {
    data: crew,
    error: crewError,
    loading: crewLoading,
  } = useApiCollection("/crew/");
  const profileError = founderError || crewError;
  const profileLoading = founderLoading || crewLoading;

  return (
    <section
      id="about"
      className="about-page"
      aria-labelledby="about-heading"
    >
      <div className="about-visual" aria-hidden="true">
        <img src={aboutImage} alt="" />
        <div className="about-visual-shade" />
      </div>

      <div className="about-content">
        <header className="about-heading">
          <h1 id="about-heading">About Us</h1>
        </header>

        <article className="about-intro">
          <div className="about-intro-text">
            <h2>Our Story</h2>
            <p>
              SOA English Café is a vibrant creative community where language,
              literature, and expression come together to inspire confident
              voices and thoughtful ideas. We serve as a space for students
              to explore the power of words through discussions, debates,
              writing, and performance while fostering clarity of thought
              and effective communication.
            </p>
          </div>
        </article>

        <div className="about-grid">
          <article className="about-panel">
            <h2>What defines us?</h2>
            <p>
              SOA English Café (SEC) is a soft skills, public speaking
              enhancement, and English literary society of Siksha 'O'
              Anusandhan University. It serves as a dynamic platform dedicated
              to strengthening students' communication abilities while
              nurturing confidence, leadership qualities, and a deeper
              appreciation for the English language and literature.
            </p>
            <p>
              SEC combines academic learning with practical exposure,
              helping students develop the skills required for effective
              expression in both professional and social settings.
            </p>
          </article>

          <article className="about-panel">
            <h2>History</h2>
            <p>
              SOA English Café was established in 2015 by a group of
              enthusiastic students and mentors with a shared vision of
              creating a space where young talent could be identified,
              encouraged, and refined.
            </p>
            <p>
              The society aims to groom students into confident speakers,
              thoughtful writers, and responsible leaders through continuous
              practice and engagement.
            </p>
          </article>

          <article className="about-panel">
            <h2>Our Goals</h2>
            <p>
              SOA English Café strives to create a supportive, vibrant,
              and inclusive platform for students to enhance their English
              language proficiency and develop strong communication skills,
              confidence, and personality.
            </p>
            <p>
              It encourages critical thinking while fostering a genuine
              appreciation for literature and creative expression through
              meaningful interaction and collaboration.
            </p>
          </article>

          <article className="about-panel">
            <h2>Our Objectives</h2>
            <p>
              SOA English Café aims to help students express themselves
              creatively and gain confidence in language and literature,
              preparing them for academic, professional, and social
              communication.
            </p>
            <p>
              We strengthen analytical and critical thinking, encourage
              creativity through literary and expressive activities, and
              build confidence in everyday communication.
            </p>
          </article>
        </div>

        <div className="about-team" aria-live="polite">
          {profileLoading && (
            <p className="about-profile-status">Loading profiles...</p>
          )}
          {profileError && (
            <p className="about-profile-status" role="alert">
              {profileError}
            </p>
          )}

          {founders.length > 0 && (
            <section className="about-team-section">
              <h2>Founder</h2>
              <div className="about-profile-grid">
                {founders.map((founder) => (
                  <ProfileCard key={founder.id} profile={founder} />
                ))}
              </div>
            </section>
          )}

          {crew.length > 0 && (
            <section className="about-team-section">
              <h2>Our Crew</h2>
              <div className="about-profile-grid">
                {crew.map((member) => (
                  <ProfileCard key={member.id} profile={member} />
                ))}
              </div>
            </section>
          )}
        </div>
      </div>
    </section>
  );
}

export default About;
