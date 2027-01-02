import { useEffect, useState } from "react";
import darkMobileVideo from "../assets/dark_theme_hero_mobile.mp4";
import lightMobileVideo from "../assets/light_theme_hero_mobile.mp4";
import "../style/hero.css";

export default function Hero({ theme }) {
  const [videoReady, setVideoReady] = useState(false);
  const [isMobile, setIsMobile] = useState(
    () => window.matchMedia("(max-width: 820px)").matches,
  );

  useEffect(() => {
    const mobileQuery = window.matchMedia("(max-width: 820px)");
    const updateViewport = (event) => setIsMobile(event.matches);

    mobileQuery.addEventListener("change", updateViewport);
    return () => mobileQuery.removeEventListener("change", updateViewport);
  }, []);

  const videoSource =
    isMobile
      ? theme === "light"
        ? lightMobileVideo
        : darkMobileVideo
      : theme === "light"
        ? "/light_theme_hero.mp4"
        : "/dark_theme_hero.mp4";

  return (
    <section className={`hero${videoReady ? " hero--ready" : ""}`}>
      <video
        key={videoSource}
        src={videoSource}
        preload="metadata"
        autoPlay
        muted
        loop
        playsInline
        fetchPriority="high"
        onLoadStart={() => setVideoReady(false)}
        onCanPlay={() => setVideoReady(true)}
        aria-label="SOA English Café hero video"
      />
    </section>
  );
}
