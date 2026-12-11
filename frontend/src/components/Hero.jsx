import { useEffect, useRef } from "react";
import "../style/hero.css";

export default function Hero({ theme }) {
  const videoRef = useRef(null);
  const videoSource =
    theme === "light"
      ? "/light_theme_hero.mp4"
      : "/dark_theme_hero.mp4";

  useEffect(() => {
    const video = videoRef.current;
    video.load();
    video.play().catch((error) => {
      console.error("Unable to play the hero video:", error);
    });
  }, [videoSource]);

  return (
    <section className="hero">
      <video
        ref={videoRef}
        src={videoSource}
        autoPlay
        muted
        loop
        playsInline
        aria-label="SOA English Café hero video"
      />
    </section>
  );
}
