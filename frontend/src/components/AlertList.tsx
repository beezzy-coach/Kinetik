import type { Alert } from "../types/api";

const ICONS = { info: "ℹ️", warning: "⚠️", danger: "🛑" } as const;

export default function AlertList({ alerts }: { alerts: Alert[] }) {
  if (alerts.length === 0) return <p className="muted">✅ Rien à signaler : ta charge est équilibrée.</p>;
  return (
    <ul className="alerts">
      {alerts.map((a) => (
        <li key={a.code} className={`alert alert-${a.severity}`}>
          <span aria-hidden>{ICONS[a.severity]}</span> {a.message}
          {/* TODO: À implémenter par le développeur (KIN-006) — lien « Pourquoi ? » vers l'explication de la règle */}
        </li>
      ))}
    </ul>
  );
}
