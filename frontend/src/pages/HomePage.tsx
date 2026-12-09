import { Link } from "react-router-dom";

const STEPS = [
  { icon: "🔗", title: "Connecte Strava", text: "Kinetik lit tes activités (lecture seule). Tes données ne sont visibles que par toi." },
  { icon: "📈", title: "Suis ta forme", text: "Forme, fatigue et fraîcheur calculées chaque jour à partir de ta fréquence cardiaque." },
  { icon: "🛟", title: "Évite la blessure", text: "Des alertes claires quand tu en fais trop, trop vite. Des règles explicites, pas de boîte noire." },
];

export default function HomePage() {
  return (
    <section className="hero">
      <h1>
        Ta forme, <span className="accent">sans boîte noire</span>.
      </h1>
      <p className="lead">
        Kinetik transforme tes activités Strava en indicateurs simples : es-tu en train de progresser, de saturer, ou prêt pour
        ta course ?
      </p>
      <Link to="/tableau-de-bord" className="button">
        Voir le tableau de bord de démo
      </Link>
      <div className="steps">
        {STEPS.map((s) => (
          <article key={s.title} className="card">
            <span className="step-icon">{s.icon}</span>
            <h2>{s.title}</h2>
            <p>{s.text}</p>
          </article>
        ))}
      </div>
    </section>
  );
}
