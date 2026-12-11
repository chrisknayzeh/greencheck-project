# Backlog GreenCheck V1

Chaque ticket devient une issue GitHub. Un commit qui contient `fixes #<numéro>` ferme l'issue correspondante.

| ID | Ticket | Priorité | Critère principal | Responsable |
|---|---|---|---|---|
| GC-01 | Valider le schéma CSV | Must | Message clair si une colonne obligatoire est absente | Data steward |
| GC-02 | Implémenter les règles GC-R01 à GC-R05 | Must | Tests unitaires verts, oracle respecté | Agent pilot |
| GC-03 | Afficher la synthèse et les anomalies | Must | 8 produits lisibles, statuts écrits en toutes lettres | Product lead |
| GC-04 | Exporter le rapport | Must | CSV avec identifiant, statut, code et message | Agent pilot |
| GC-05 | Filtrer par statut | Should | Filtre sans recharger | Product lead |
| GC-06 | Améliorer l'interface | Could | Lisibilité mobile | Équipe |

## Definition of Ready
- [ ] Entrées et sorties connues
- [ ] Règles ou maquette disponibles
- [ ] Cas de test défini
- [ ] Dépendances identifiées

## Definition of Done
- [ ] Critères d'acceptation satisfaits
- [ ] Diff relu par une autre personne
- [ ] Tests passés et preuve conservée
- [ ] Documentation mise à jour
