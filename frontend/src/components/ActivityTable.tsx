import { SPORT_ICONS, SPORT_LABELS, formatDate, formatDistance, formatDuration } from "../lib/format";
import type { Activity } from "../types/api";

export default function ActivityTable({ activities }: { activities: Activity[] }) {
  // TODO: À implémenter par le développeur (KIN-005) — filtres par sport et par période
  return (
    <table className="table">
      <thead>
        <tr>
          <th>Date</th>
          <th>Séance</th>
          <th>Durée</th>
          <th>Distance</th>
          <th>Allure</th>
          <th>FC moy.</th>
          <th>Charge</th>
        </tr>
      </thead>
      <tbody>
        {activities.map((a) => (
          <tr key={a.id}>
            <td>{formatDate(a.start_date)}</td>
            <td>
              <span title={SPORT_LABELS[a.sport_type] ?? a.sport_type}>{SPORT_ICONS[a.sport_type] ?? "🏅"}</span> {a.name}
            </td>
            <td>{formatDuration(a.moving_time_s)}</td>
            <td>{formatDistance(a.distance_m)}</td>
            <td className="muted">—{/* KIN-002 */}</td>
            <td>{a.average_heartrate ? `${Math.round(a.average_heartrate)} bpm` : "—"}</td>
            <td>
              <strong>{Math.round(a.load)}</strong>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
