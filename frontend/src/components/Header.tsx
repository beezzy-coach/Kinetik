import { NavLink } from "react-router-dom";

const LINKS = [
  { to: "/tableau-de-bord", label: "Tableau de bord" },
  { to: "/activites", label: "Activités" },
  { to: "/reglages", label: "Réglages" },
];

export default function Header() {
  // TODO: À implémenter par le développeur (KIN-007) — menu burger en dessous de 640 px
  return (
    <header className="header">
      <NavLink to="/" className="logo">
        ⚡ Kinetik
      </NavLink>
      <nav>
        {LINKS.map((l) => (
          <NavLink key={l.to} to={l.to} className={({ isActive }) => (isActive ? "nav-link active" : "nav-link")}>
            {l.label}
          </NavLink>
        ))}
      </nav>
    </header>
  );
}
