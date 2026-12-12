
import substackDark from "../assets/substack_dark.png";
import substackLight from "../assets/substack_light.png";
import { getSubstackEmbedUrl } from "../utils/substackConfig.js";
import { useApiCollection } from "../utils/api.js";
import "../style/substack.css";

const socialLinks = [
    {
        name: "Email",
        url: "https://mail.google.com/mail/?view=cm&fs=1&to=englishcafeiter%40gmail.com&su=Hello%20SOA%20English%20Cafe%20Team&body=Dear%20SOA%20English%20Cafe%20Team%2C%0A%0AI%20am%20reaching%20out%20regarding%20...%0A%0ABest%20regards%2C%0A",
        icon: (
            <>
                <rect x="2" y="4" width="20" height="16" rx="2" />
                <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" />
            </>
        ),
    },
    {
        name: "Instagram",
        url: "https://www.instagram.com/soaenglishcafe/",
        icon: (
            <>
                <rect x="3" y="3" width="18" height="18" rx="5" />
                <circle cx="12" cy="12" r="4" />
                <circle cx="17.5" cy="6.5" r="1" />
            </>
        ),
    },
    {
        name: "LinkedIn",
        url: "https://www.linkedin.com/company/soa-english-cafe/",
        icon: (
            <>
                <rect x="3" y="9" width="4" height="12" />
                <circle cx="5" cy="5" r="2" />
                <path d="M11 21V9h4v2c1-1.5 2.3-2.2 4-2.2 3 0 3 2.4 3 5V21h-4v-6.3c0-1.5-.3-2.7-1.8-2.7-1.7 0-2.2 1.3-2.2 2.7V21Z" />
            </>
        ),
    },
    {
        name: "YouTube",
        url: "https://www.youtube.com/@soaenglishcafe",
        icon: (
            <>
                <path d="M22 12c0-3-.3-5-1-6-.6-.9-1.5-1-3-1.2C16.5 4.5 14.5 4.5 12 4.5S7.5 4.5 6 4.8c-1.5.2-2.4.3-3 1.2-.7 1-1 3-1 6s.3 5 1 6c.6.9 1.5 1 3 1.2 1.5.3 3.5.3 6 .3s4.5 0 6-.3c1.5-.2 2.4-.3 3-1.2.7-1 1-3 1-6Z" />
                <path d="m10 9 5 3-5 3Z" />
            </>
        ),
    },
    {
        name: "WhatsApp",
        url: "https://whatsapp.com/channel/0029Vb6JcIaJ3jusMXZ6TT3q",
        icon: (
            <>
                <path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 8.9 8.9 0 0 1-3.8-.9L3 21l1.9-5a8.6 8.6 0 0 1-1-4.2 8.5 8.5 0 0 1 8.6-8.4 8.4 8.4 0 0 1 8.5 8.1Z" />
                <path d="M8.2 7.7c.2-.4.4-.4.7-.4h.5c.2 0 .4.1.5.4l.8 1.9c.1.3.1.5-.1.7l-.6.7c-.2.2-.2.4-.1.6.4.8 1 1.5 1.7 2 .7.5 1.4.8 1.9 1 .3.1.5.1.7-.2l.8-1c.2-.2.4-.3.7-.2l1.8.8c.3.1.5.3.5.5 0 .3-.1 1.1-.7 1.7-.6.6-1.4.9-2.2.7-1-.2-2.4-.8-4.2-2.4-1.5-1.3-2.5-3-2.8-4.1-.2-.7.1-1.4.6-1.9Z" />
            </>
        ),
    },
];


function SocialIcon({ name, url, children }) {
    const isEmail = name === "Email";

    return (

        <a
            href={url}
            target="_blank"
            rel="noopener noreferrer"
            aria-label={
                isEmail
                    ? "Send an email to SOA English Café"
                    : `Visit SOA English Café on ${name}`
            }
            title={isEmail ? "Email us" : name}
        >
            <svg
                viewBox="0 0 24 24"
                width="24"
                height="24"
                fill="none"
                stroke="currentColor"
                strokeWidth="1.8"
                strokeLinecap="round"
                strokeLinejoin="round"
                aria-hidden="true"
                focusable="false"
            >
                {children}
            </svg>
        </a>
    );
}

export default function Substack({ theme = "light" }) {
    const backgroundImage =
        theme === "dark" ? substackDark : substackLight;
    const {
        data: newsletters,
        error: newsletterError,
    } = useApiCollection("/newsletters/");
    const latestNewsletter = newsletters[0];

    return (
        <>
            <section
                className={`substack-section ${theme}`}
                style={{ backgroundImage: `url("${backgroundImage}")` }}
                aria-labelledby="substack-heading"
            >
                <div className="footer-center">
                    <div className="footer-articles">
                        <h2 id="substack-heading">
                            Subscribe to Our Articles
                        </h2>

                        <p className="substack-description">
                            Get the latest updates, stories, and English
                            learning tips delivered straight to your inbox.
                        </p>



                        {newsletterError && (
                            <p className="substack-status" role="alert">
                                Latest newsletter PDF is unavailable.
                            </p>
                        )}
                    </div>

                    <div className="card-main">
                        <div className="substack-container">
                            <iframe
                                src={getSubstackEmbedUrl()}
                                title="SOA English Café Newsletter Subscription"
                                width="100%"
                                height="320"
                                frameBorder="0"
                                scrolling="no"
                                loading="lazy"
                                referrerPolicy="strict-origin-when-cross-origin"
                            />
                        </div>
                    </div>
                </div>
            </section>

            <footer className="footer">
                <nav
                    className="footer-socials"
                    aria-label="Social media links"
                >
                    {socialLinks.map((social) => (
                        <SocialIcon
                            key={social.name}
                            name={social.name}
                            url={social.url}
                        >
                            {social.icon}
                        </SocialIcon>
                    ))}
                </nav>

                <p className="footer-copyright">
                    © {new Date().getFullYear()} SOA English Café.
                    All rights reserved.
                </p>
            </footer>
        </>
    );
}
