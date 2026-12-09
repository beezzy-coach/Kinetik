import type { FitnessPoint } from "../types/api";

const WIDTH = 760;
const HEIGHT = 260;
const PAD = { top: 16, right: 16, bottom: 28, left: 40 };

const SERIES = [
  { key: "ctl", label: "Forme (CTL)", color: "var(--ctl)" },
  { key: "atl", label: "Fatigue (ATL)", color: "var(--atl)" },
  { key: "tsb", label: "Fraîcheur (TSB)", color: "var(--tsb)" },
] as const;

/**
 * Graphique SVG fait main (pas de librairie) pour que le code reste lisible par des débutants.
 * TODO: À implémenter par le développeur (KIN-015) — infobulle au survol (jour + 3 valeurs)
 * TODO: À implémenter par le développeur (KIN-015) — barres de charge quotidienne en arrière-plan
 */
export default function FitnessChart({ points }: { points: FitnessPoint[] }) {
  if (points.length < 2) return <p className="muted">Pas assez de données pour tracer la courbe.</p>;

  const values = points.flatMap((p) => [p.ctl, p.atl, p.tsb]);
  const min = Math.min(0, ...values);
  const max = Math.max(...values);
  const x = (i: number) => PAD.left + (i / (points.length - 1)) * (WIDTH - PAD.left - PAD.right);
  const y = (v: number) => PAD.top + ((max - v) / (max - min || 1)) * (HEIGHT - PAD.top - PAD.bottom);

  const path = (key: (typeof SERIES)[number]["key"]) =>
    points.map((p, i) => `${i === 0 ? "M" : "L"}${x(i).toFixed(1)},${y(p[key]).toFixed(1)}`).join(" ");

  const ticks = [min, 0, max / 2, max].filter((v, i, arr) => arr.indexOf(v) === i);

  return (
    <figure className="chart">
      <svg viewBox={`0 0 ${WIDTH} ${HEIGHT}`} role="img" aria-label="Évolution de la forme, de la fatigue et de la fraîcheur">
        {ticks.map((t) => (
          <g key={t}>
            <line x1={PAD.left} x2={WIDTH - PAD.right} y1={y(t)} y2={y(t)} className={t === 0 ? "axis-zero" : "grid"} />
            <text x={PAD.left - 6} y={y(t) + 4} textAnchor="end" className="tick">
              {Math.round(t)}
            </text>
          </g>
        ))}
        {SERIES.map((s) => (
          <path key={s.key} d={path(s.key)} fill="none" stroke={s.color} strokeWidth={2} />
        ))}
        <text x={PAD.left} y={HEIGHT - 6} className="tick">
          {points[0].day}
        </text>
        <text x={WIDTH - PAD.right} y={HEIGHT - 6} textAnchor="end" className="tick">
          {points[points.length - 1].day}
        </text>
      </svg>
      <figcaption className="legend">
        {SERIES.map((s) => (
          <span key={s.key}>
            <i style={{ background: s.color }} /> {s.label}
          </span>
        ))}
      </figcaption>
    </figure>
  );
}
