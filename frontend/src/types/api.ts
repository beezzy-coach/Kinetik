// Types miroirs des schémas Pydantic (backend/app/schemas.py).
// TODO: À implémenter par le développeur (KIN-018) — les générer depuis /openapi.json (openapi-typescript).

export type SportType = "Run" | "Ride" | "Swim" | "Walk" | string;

export interface Activity {
  id: number;
  name: string;
  sport_type: SportType;
  start_date: string; // ISO 8601
  moving_time_s: number;
  distance_m: number;
  total_elevation_gain_m: number;
  average_heartrate: number | null;
  load: number;
}

export interface FitnessPoint {
  day: string; // YYYY-MM-DD
  load: number;
  ctl: number;
  atl: number;
  tsb: number;
}

export type Severity = "info" | "warning" | "danger";

export interface Alert {
  code: string;
  severity: Severity;
  message: string;
}

export interface Fitness {
  points: FitnessPoint[];
  ramp_rate: number;
  alerts: Alert[];
}

export interface StravaStatus {
  mock: boolean;
  configured: boolean;
  connected: boolean;
}
