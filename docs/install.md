# Installation du module gn_module_individuals

## Prérequis
GeoNature >= 2.18
UsersHub

## Installation

1. Récupérer les sources sur Github

```
git clone https://github.com/PnX-SI/gn_module_individuals.git
```

2. Installation du module :

```
source ~/geonature/backend/venv/bin/activate
geonature install-gn-module ~/gn_module_individuals_managment INDIVIDUALS_MANAGEMENT
```

3. Copie du fichier de configuration

Penser à copier le fichier `individuals_management_config.toml` (ou créer un lien symbolique, mieux) sous `~/geonature/config/`

4. Permissions

Soit, donner tous les droits au groupe admin (Grp_admin) :

```
geonature permissions supergrant --nom Grp_admin --yes
```

Soit, via l'interface d'administration attribuer des droits d'accès à ce module souhaités pour le groupe administrateur et autres utilisateurs.

## Configuration des champs additionnels

### Pour le module **Gestion des individus**

Pour activer les champs additionels pour le module `INDIVIDUALS_MANAGEMENT`, se connecter à la base de données, passer à `true` la colonne `support_additional_fields` de la table `gn_commons.t_modules` :

```sql
UPDATE gn_commons.t_modules 
SET support_additional_fields = true
WHERE module_code = 'INDIVIDUALS_MANAGEMENT';
```

Pour activer les champs additionels pour l'objet `INDIVIDUALS`, passer à `true` la colonne `support_additional_fields` de la table `gn_permissions.t_objects` :

```sql
UPDATE gn_permissions.t_objects 
SET support_additional_fields = true
WHERE code_object = 'INDIVIDUALS';
```

### Pour occtax

> [!NOTE]
> Exemple de cas d'utilisation : Si vous souhaitez pouvoir renseigner vos informations de captures
dans occtax, vous devrez configurer des champs additionnels relatif à un jeu de donnée spécifique (ex: JDD capture tétras lyre)
> - au niveau du relevé, pour renseigner par exemple le type de capture
> - au niveau du dénombrement, pour renseigner par exemple les informations de biométrie, d'anesthésie

Pour activer les champs additionels pour le module `OCCTAX`, se connecter à la base de données, passer à `true` la colonne `support_additional_fields` de la table `gn_commons.t_modules` :

```sql
UPDATE gn_commons.t_modules 
SET support_additional_fields = true
WHERE module_code = 'OCCTAX';
```

Pour activer les champs additionels pour les objets `OCCTAX_DENOMBREMENT / OCCTAX_RELEVE /OCCTAX_OCCURRENCE`, passer à `true` la colonne `support_additional_fields` de la table `gn_permissions.t_objects` :

```sql
UPDATE gn_permissions.t_objects 
SET support_additional_fields = true
WHERE code_object IN ('OCCTAX_DENOMBREMENT','OCCTAX_RELEVE','OCCTAX_OCCURRENCE');
```

## Données de test

Les données de démonstration (individus, dispositifs, relevés Occtax de test)
vivent dans une branche Alembic dédiée, `individuals-samples`, séparée de la
branche principale `individuals`. Elle n'est donc jamais appliquée par
`geonature db autoupgrade`. Pour l'installer :

```bash
GEONATURE_CONFIG_FILE=... geonature db upgrade individuals-samples@head
```