// Données factices utilisées quand l'API ne répond pas (bandeau d'avertissement affiché).
import type { Activity, Fitness, FitnessPoint } from "../types/api";

const today = new Date();
const isoDay = (daysAgo: number) => new Date(today.getTime() - daysAgo * 86_400_000).toISOString().slice(0, 10);

export const mockActivities: Activity[] = [
  { id: 6, name: "Sortie longue", sport_type: "Run", start_date: `${isoDay(1)}T07:30:00Z`, moving_time_s: 5820, distance_m: 16890, total_elevation_gain_m: 180, average_heartrate: 147.2, load: 142.6 },
  { id: 5, name: "Sortie vélo du dimanche", sport_type: "Ride", start_date: `${isoDay(2)}T08:00:00Z`, moving_time_s: 9900, distance_m: 76200, total_elevation_gain_m: 820, average_heartrate: 136.4, load: 176.3 },
  { id: 4, name: "Natation", sport_type: "Swim", start_date: `${isoDay(4)}T12:15:00Z`, moving_time_s: 2700, distance_m: 1650, total_elevation_gain_m: 0, average_heartrate: null, load: 0 },
  { id: 3, name: "Fractionné 10 x 400 m", sport_type: "Run", start_date: `${isoDay(5)}T18:30:00Z`, moving_time_s: 3240, distance_m: 10300, total_elevation_gain_m: 20, average_heartrate: 158.9, load: 98.1 },
  { id: 2, name: "Vélotaf", sport_type: "Ride", start_date: `${isoDay(6)}T07:45:00Z`, moving_time_s: 1980, distance_m: 12900, total_elevation_gain_m: 35, average_heartrate: 122.0, load: 26.4 },
  { id: 1, name: "Footing", sport_type: "Run", start_date: `${isoDay(7)}T18:00:00Z`, moving_time_s: 2700, distance_m: 7800, total_elevation_gain_m: 30, average_heartrate: 141.5, load: 58.7 },
];

export function mockFitness(days: number): Fitness {
  const points: FitnessPoint[] = [];
  let ctl = 38;
  let atl = 35;
  for (let i = days - 1; i >= 0; i--) {
    const load = i % 7 === 3 ? 0 : 45 + 40 * Math.sin(i / 5) + (i % 7 === 0 ? 70 : 0);
    const tsb = ctl - atl;
    ctl += (load - ctl) / 42;
    atl += (load - atl) / 7;
    points.push({ day: isoDay(i), load: Math.max(0, +load.toFixed(1)), ctl: +ctl.toFixed(1), atl: +atl.toFixed(1), tsb: +tsb.toFixed(1) });
  }
  return {
    points,
    ramp_rate: 5.6,
    alerts: [{ code: "RAMP_RATE_HIGH", severity: "warning", message: "Progression rapide (+5.6 points en 7 jours). Garde un œil sur ta récupération." }],
  };
}
