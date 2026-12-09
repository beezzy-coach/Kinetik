import { Link } from "react-router-dom";

export default function NotFoundPage() {
  return (
    <section className="not-found">
      <p className="not-found-icon" aria-hidden>
        🏃💨
      </p>
      <h1>Hors parcours !</h1>
      <p className="muted">Cette page n'existe pas (ou plus).</p>
      <Link to="/tableau-de-bord" className="button">
        Retour au tableau de bord
      </Link>
      <p>
        <Link to="/">ou revenir à l'accueil</Link>
      </p>
    </section>
  );
}
