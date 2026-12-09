## Ticket

Closes #

## Ce que fait cette PR

<!-- 2 ou 3 phrases. Une capture d'écran si l'interface change. -->

## Comment tester

1.

## Checklist

- [ ] `ruff check . && mypy app && pytest` (backend) et `npm run build` (frontend) passent
- [ ] Le `TODO (KIN-0XX)` et le `@pytest.mark.skip` du ticket sont retirés
- [ ] Les données restent filtrées sur l'utilisateur courant (R-01), aucune donnée Strava vers une IA (R-02)
- [ ] Pas de secret commité
