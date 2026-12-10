import { useEffect, useState } from "react";
import { api } from "../lib/api";
import type { StravaStatus } from "../types/api";

export default function SettingsPage() {
  const [status, setStatus] = useState<StravaStatus | null>(null);

  useEffect(() => {
    api.stravaStatus().then((r) => setStatus(r.data));
  }, []);

  return (
    <section>
      <h1>Réglages</h1>

      <div className="card">
        <h2>Strava</h2>
        {status?.mock && (
          <p className="muted">
            Mode démo : l'API sert des activités factices. Voir la page « API Strava » du wiki pour brancher ta propre appli Strava.
          </p>
        )}
        {/* TODO: À implémenter par le développeur (KIN-012) — utiliser le bouton officiel « Connect with Strava » */}
        <a className="button button-strava" href={api.stravaConnectUrl} aria-disabled={!status?.configured}>
          Connecter Strava
        </a>
        {/* TODO: À implémenter par le développeur (KIN-019) — bouton « Déconnecter et supprimer mes données » */}
      </div>

      <div className="card">
        <h2>Profil physiologique</h2>
        <p className="muted">Fréquence cardiaque de repos et maximale : nécessaires au calcul de la charge.</p>
        {/* TODO: À implémenter par le développeur (KIN-016) — formulaire FC repos / FC max / sexe + recalcul des charges */}
      </div>
    </section>
  );
}
