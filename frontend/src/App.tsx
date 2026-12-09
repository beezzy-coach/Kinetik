import { Route, Routes } from "react-router-dom";
import Header from "./components/Header";
import ActivitiesPage from "./pages/ActivitiesPage";
import DashboardPage from "./pages/DashboardPage";
import HomePage from "./pages/HomePage";
import NotFoundPage from "./pages/NotFoundPage";
import SettingsPage from "./pages/SettingsPage";

export default function App() {
  return (
    <>
      <Header />
      <main className="container">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/tableau-de-bord" element={<DashboardPage />} />
          <Route path="/activites" element={<ActivitiesPage />} />
          <Route path="/reglages" element={<SettingsPage />} />
          <Route path="*" element={<NotFoundPage />} />
        </Routes>
      </main>
      <footer className="footer">
        {/* Exigence de la charte Strava : afficher « Powered by Strava » partout où l'on montre ses données */}
        <span>Kinetik · projet open source Beezzy</span>
        <span className="powered">Powered by Strava</span>
      </footer>
    </>
  );
}
