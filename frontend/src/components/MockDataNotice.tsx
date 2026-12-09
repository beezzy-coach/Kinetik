export default function MockDataNotice({ visible }: { visible: boolean }) {
  if (!visible) return null;
  return (
    <div className="notice" role="status">
      ⚠️ API injoignable : données factices affichées. Lancez <code>docker compose up</code> pour les vraies données de démo.
    </div>
  );
}
