import type { Activity, Fitness, StravaStatus } from "../types/api";
import { mockActivities, mockFitness } from "./mockData";

const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

/** Version de démonstration en ligne (GitHub Pages) : pas d'API, uniquement des données factices. */
export const DEMO = import.meta.env.VITE_DEMO === "true";

export interface ApiResult<T> {
  data: T;
  /** true si l'API n'a pas répondu et que l'on affiche des données factices */
  mock: boolean;
}

async function get<T>(path: string): Promise<T> {
  if (DEMO) throw new Error("Version de démonstration : pas d'API");
  // TODO: À implémenter par le développeur (KIN-011) — ajouter le header Authorization: Bearer <jwt>
  const res = await fetch(`${API_URL}${path}`);
  if (!res.ok) throw new Error(`${res.status} ${res.statusText}`);
  return res.json() as Promise<T>;
}

/** Appelle l'API ; en cas d'échec réseau, renvoie les données factices pour pouvoir travailler sur l'UI seule. */
async function withFallback<T>(path: string, fallback: () => T): Promise<ApiResult<T>> {
  try {
    return { data: await get<T>(path), mock: false };
  } catch {
    return { data: fallback(), mock: true };
  }
}

export const api = {
  activities: (limit = 50) => withFallback<Activity[]>(`/api/activities?limit=${limit}`, () => mockActivities.slice(0, limit)),
  fitness: (days = 90) => withFallback<Fitness>(`/api/fitness?days=${days}`, () => mockFitness(days)),
  stravaStatus: () =>
    withFallback<StravaStatus>("/api/strava/status", () => ({ mock: true, configured: false, connected: false })),
  stravaConnectUrl: `${API_URL}/api/strava/connect`,
};
