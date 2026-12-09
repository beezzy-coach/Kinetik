export function formatDistance(meters: number): string {
  if (meters < 1000) return `${Math.round(meters)} m`;
  return `${(meters / 1000).toLocaleString("fr-FR", { maximumFractionDigits: 1 })} km`;
}

/** 5820 -> "1 h 37" ; 2700 -> "45 min" */
export function formatDuration(seconds: number): string {
  const h = Math.floor(seconds / 3600);
  const m = Math.round((seconds % 3600) / 60);
  return h > 0 ? `${h} h ${String(m).padStart(2, "0")}` : `${m} min`;
}

export function formatDate(iso: string): string {
  return new Date(iso).toLocaleDateString("fr-FR", { weekday: "short", day: "numeric", month: "short" });
}

// TODO: À implémenter par le développeur (KIN-002)
// formatPace(distance_m, moving_time_s, sport_type) :
//   - Run / Walk -> allure "5'12\"/km"
//   - Ride       -> vitesse "27,4 km/h"
//   - Swim       -> allure "2'05\"/100 m"
// puis l'afficher dans la colonne « Allure » de ActivityTable.

export const SPORT_LABELS: Record<string, string> = {
  Run: "Course",
  Ride: "Vélo",
  Swim: "Natation",
  Walk: "Marche",
};

export const SPORT_ICONS: Record<string, string> = {
  Run: "🏃",
  Ride: "🚴",
  Swim: "🏊",
  Walk: "🚶",
};
