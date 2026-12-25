import { useEffect, useRef, useState } from "react";
import "../style/hero.css";

export default function Hero({ theme }) {
  const videoRef = useRef(null);
  const [videoReady, setVideoReady] = useState(false);
  const videoSource =
    theme === "light"
      ? "/light_theme_hero.mp4"
      : "/dark_theme_hero.mp4";

  useEffect(() => {
    setVideoReady(false);
    const video = videoRef.current;
    video.load();
    video.play().catch((error) => {
      console.error("Unable to play the hero video:", error);
    });
  }, [videoSource]);

  return (
    <section className={`hero${videoReady ? " hero--ready" : ""}`}>
      <video
        ref={videoRef}
        key={videoSource}
        src={videoSource}
        preload="auto"
        autoPlay
        muted
        loop
        playsInline
        fetchPriority="high"
        onCanPlay={() => setVideoReady(true)}
        aria-label="SOA English Café hero video"
      />
    </section>
  );
}
