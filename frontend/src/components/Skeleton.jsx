import "./skeleton.css";

export function Skeleton({ className = "" }) {
  return <span className={`skeleton ${className}`} aria-hidden="true" />;
}

export function SkeletonCards({ count = 3, className = "" }) {
  return (
    <div className={`skeleton-card-grid ${className}`} aria-hidden="true">
      {Array.from({ length: count }, (_, index) => (
        <div className="skeleton-card" key={index}>
          <Skeleton className="skeleton-card__image" />
          <Skeleton className="skeleton-card__title" />
          <Skeleton className="skeleton-card__line" />
        </div>
      ))}
    </div>
  );
}
