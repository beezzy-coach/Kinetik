import { useEffect, useState } from "react";
import ActivityTable from "../components/ActivityTable";
import MockDataNotice from "../components/MockDataNotice";
import { api } from "../lib/api";
import type { Activity } from "../types/api";

export default function ActivitiesPage() {
  const [activities, setActivities] = useState<Activity[] | null>(null);
  const [mock, setMock] = useState(false);

  useEffect(() => {
    api.activities(100).then((r) => {
      setActivities(r.data);
      setMock(r.mock);
    });
  }, []);

  return (
    <section>
      <MockDataNotice visible={mock} />
      <div className="page-title">
        <h1>Mes activités</h1>
        {/* TODO: À implémenter par le développeur (KIN-013) — bouton « Synchroniser avec Strava » */}
      </div>
      <div className="card">
        {activities ? <ActivityTable activities={activities} /> : <p className="muted">Chargement…</p>}
      </div>
    </section>
  );
}
