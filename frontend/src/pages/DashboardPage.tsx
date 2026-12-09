import { useEffect, useState } from "react";
import AlertList from "../components/AlertList";
import FitnessChart from "../components/FitnessChart";
import MockDataNotice from "../components/MockDataNotice";
import StatTile from "../components/StatTile";
import { api } from "../lib/api";
import type { Fitness } from "../types/api";

const PERIODS = [42, 90, 180];

export default function DashboardPage() {
  const [days, setDays] = useState(90);
  const [fitness, setFitness] = useState<Fitness | null>(null);
  const [mock, setMock] = useState(false);

  useEffect(() => {
    api.fitness(days).then((r) => {
      setFitness(r.data);
      setMock(r.mock);
    });
  }, [days]);

  if (!fitness) return <p className="muted">Chargement…</p>;
  const last = fitness.points[fitness.points.length - 1];

  return (
    <section>
      <MockDataNotice visible={mock} />
      <div className="page-title">
        <h1>Ma forme</h1>
        <div className="segmented" role="group" aria-label="Période">
          {PERIODS.map((p) => (
            <button key={p} className={p === days ? "active" : ""} onClick={() => setDays(p)}>
              {p} j
            </button>
          ))}
        </div>
      </div>

      <div className="tiles">
        <StatTile label="Forme (CTL)" value={last.ctl} hint="moyenne 42 jours" />
        <StatTile label="Fatigue (ATL)" value={last.atl} hint="moyenne 7 jours" />
        <StatTile label="Fraîcheur (TSB)" value={last.tsb} hint="forme − fatigue" />
        <StatTile label="Progression 7 j" value={`${fitness.ramp_rate > 0 ? "+" : ""}${fitness.ramp_rate}`} hint="points de CTL" />
      </div>

      <div className="card">
        <FitnessChart points={fitness.points} />
      </div>

      <div className="card">
        <h2>Alertes du jour</h2>
        <AlertList alerts={fitness.alerts} />
      </div>

      {/* TODO: À implémenter par le développeur (KIN-014) — graphique « Volume par semaine » */}
      {/* TODO: À implémenter par le développeur (KIN-021) — carte « Ma semaine conseillée » */}
    </section>
  );
}
