"""Insert additional fields for the workshop

Individuals-samples demo data.

Standalone "individuals-samples" branch: not applied by `geonature db
autoupgrade`, run manually (or in CI) with:
    geonature db upgrade individuals-samples@head

Revision ID: smpl0005_additional_data_tmp
Revises:
Create Date: 2026-12-01 00:00:00.000000

"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "smpl0005_additional_data_tmp"
down_revision = "smpl0004_monitoring"


AF_NAME = "Champs additionels à tester pour le Workshop avec les collègues"

# Datasets created for the demo, keyed by their dataset_shortname.
DATASETS = {
    "CAPTURES_BOUQUETIN_TEST": {
        "dataset_name": "Individus et captures bouquetins TEST",
        "dataset_desc": "Individus et captures (pose de marquage, mesures) des bouquetins de test",
        "module_code": "OCCTAX",
        "collecting_method": 405,
    },
    "CAPTURES_TETRAS_TEST": {
        "dataset_name": "Individus et captures tétras-lyre TEST",
        "dataset_desc": "Individus et captures (pose de marquage, mesures) des tétras-lyre de test",
        "module_code": "OCCTAX",
        "collecting_method": 405,
    },
    "OCCTAX_BOUQMARQ_TEST": {
        "dataset_name": "Occtax bouquetins marqués TEST",
        "dataset_desc": "Relevés Occtax (observations de terrain, suivi GPS) de test du module Individus",
        "module_code": "OCCTAX",
        "collecting_method": 396,
    },
}

# Additional fields created for the demo,
# widget/nomenclature-free fields resolve id_widget by widget_name so they
# don't depend on the numeric id assigned to each row by GeoNature core.
ADDITIONAL_FIELDS = {
    "birth_year": {
        "field_label": "Année de naissance",
        "description": "Année estimée de naissance",
        "widget_name": "number",
        "field_order": 1,
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
    },
    "death_date": {
        "field_label": "Date du décès",
        "description": "Date du décès présumée",
        "widget_name": "date",
        "field_order": 2,
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
    },
    "feather_obs": {
        "field_label": "Plumage",
        "description": "Observations du plumage",
        "widget_name": "text",
        "field_order": 3,
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
    },
    "capture_type": {
        "field_label": "Type de capture",
        "description": "Technique utilisée pour capturer l'individu",
        "widget_name": "select",
        "field_order": 1,
        "object_code": "OCCTAX_RELEVE",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Cage", "value": "Cage"},
            {"label": "Filet", "value": "Filet"},
            {"label": "Téléanesthésie", "value": "Téléanesthésie"},
        ],
        "required": True,
    },
    "capture_event": {
        "field_label": "Type d'évènement",
        "description": "Nature de l'évènement de capture",
        "widget_name": "select",
        "field_order": 2,
        "object_code": "OCCTAX_RELEVE",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Capture", "value": "Capture"},
            {"label": "Recapture", "value": "Recapture"},
            {"label": "Cadavre", "value": "Cadavre"},
            {"label": "Accident de capture", "value": "Accident de capture"},
        ],
        "required": True,
    },
    "locality": {
        "field_label": "Lieu-dit",
        "description": "Nom du lieu-dit",
        "widget_name": "text",
        "field_order": 3,
        "object_code": "OCCTAX_RELEVE",
        "module_code": "OCCTAX",
    },
    "weight": {
        "field_label": "Poids (kg)",
        "description": "Poids mesuré lors de la capture",
        "widget_name": "number",
        "quantitative": True,
        "unity": "kg",
        "field_order": 1,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "required": True,
    },
    "temperature": {
        "field_label": "Température",
        "description": "Température de l'animal",
        "widget_name": "number",
        "quantitative": True,
        "unity": "°C",
        "field_order": 1,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "required": True,
    },
    "heart_rate": {
        "field_label": "Fréquence cardiaque",
        "description": "Fréquence cardiaque",
        "widget_name": "number",
        "quantitative": True,
        "unity": "bpm",
        "field_order": 2,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "required": True,
    },
    "pregnant": {
        "field_label": "Gestation",
        "description": "Résultat de l'échographie ou de la palpation",
        "widget_name": "radio",
        "field_order": 2,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Oui", "value": "true"},
            {"label": "Non", "value": "false"},
        ],
    },
    "anesthesia-context": {
        "field_label": "Anesthésie - contexte",
        "description": "Nombre de tirs, Distance tir, Commentaires",
        "widget_name": "textarea",
        "field_order": 3,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
    },
    "anesthesia-hour": {
        "field_label": "Anesthésie - heure",
        "description": "Heure de l'injection",
        "widget_name": "time",
        "field_order": 3,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
    },
    "anesthesia-location": {
        "field_label": "Anesthésie - localisation",
        "description": "Localisation de l'injection",
        "widget_name": "select",
        "field_order": 3,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Choisir nomenclature", "value": ""},
        ],
    },
    "anesthesia-product": {
        "field_label": "Anesthésie - produits",
        "description": "Produits injectés",
        "widget_name": "select",
        "field_order": 3,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Xylazine + Kétamine", "value": ""},
            {"label": "Nerfasin + Kétamine", "value": ""},
            {"label": "Hellabrun", "value": ""},
            {"label": "...", "value": ""},
        ],
    },
    "anesthesia-dosage": {
        "field_label": "Anesthésie - posologie",
        "description": "Dosage des produits injectés",
        "widget_name": "number",
        "quantitative": True,
        "field_order": 3,
        "unity": "mL",
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
    },
    "antidote-hour": {
        "field_label": "Antidote - heure",
        "description": "Heure de l'injection",
        "widget_name": "time",
        "field_order": 4,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
    },
    "antidote-product": {
        "field_label": "Antidote - produits",
        "description": "Produits injectés",
        "widget_name": "select",
        "field_order": 4,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Antidorm", "value": ""},
            {"label": "Antisedan", "value": ""},
            {"label": "Atpamezol", "value": ""},
            {"label": "...", "value": ""},
        ],
    },
    "antidote-dosage": {
        "field_label": "Antidote - posologie",
        "description": "Dosage des produits injectés",
        "widget_name": "number",
        "quantitative": True,
        "field_order": 4,
        "unity": "mL",
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
    },
    "mesures-location": {
        "field_label": "Biométrie - localisation",
        "description": "Localisation de la mesure",
        "widget_name": "select",
        "field_order": 5,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Choisir nomenclature", "value": ""},
        ],
    },
    "mesures-value": {
        "field_label": "Biométrie - mesure",
        "description": "Mesure",
        "widget_name": "number",
        "quantitative": True,
        "field_order": 5,
        "unity": "cm",
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
    },
    "population": {
        "field_label": "Population",
        "description": "Population",
        "widget_name": "select",
        "field_order": 6,
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
        "field_values": [
            {"label": "Encombres", "value": ""},
            {"label": "Frontière", "value": ""},
            {"label": "Maurienne", "value": ""},
            {"label": "Maurienne ?", "value": ""},
            {"label": "Peisey/Champagny", "value": ""},
        ],
    },
    "subpopulation": {
        "field_label": "Sous-population",
        "description": "Sous-population",
        "widget_name": "select",
        "field_order": 6,
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
        "field_values": [
            {"label": "Bessans", "value": ""},
            {"label": "Bonneval", "value": ""},
            {"label": "Champagny", "value": ""},
            {"label": "Encombres", "value": ""},
            {"label": "Modane", "value": ""},
            {"label": "Peisey", "value": ""},
            {"label": "Pralognan", "value": ""},
            {"label": "Pralognan ?", "value": ""},
            {"label": "Termignon", "value": ""},
            {"label": "Termignon ?", "value": ""},
            {"label": "Tignes/Val d'Isères", "value": ""},
        ],
    },
    "body_condition": {
        "field_label": "Etat physiologique",
        "description": "Etat physiologique",
        "widget_name": "select",
        "field_order": 1,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Très maigre", "value": ""},
            {"label": "Maigre", "value": ""},
            {"label": "Bon état", "value": ""},
            {"label": "Embonpoint", "value": ""},
        ],
    },
    "with_young": {
        "field_label": "Femelle suitée",
        "description": "Présence d'un jeune accompagnant la femelle",
        "widget_name": "select",
        "field_order": 2,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Certain", "value": ""},
            {"label": "Probable", "value": ""},
            {"label": "Possible", "value": ""},
            {"label": "Absence", "value": ""},
        ],
    },
    "pregnant_obs": {
        "field_label": "Femelle gestante",
        "description": "Constat de gestation par observation",
        "widget_name": "radio",
        "field_order": 3,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Oui", "value": "true"},
            {"label": "Non", "value": "false"},
        ],
    },
    "keratoconjunctivitis": {
        "field_label": "Kérato-conjonctivite",
        "description": "Constat kérato-conjonctivite par observation",
        "widget_name": "select",
        "field_order": 4,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Atteint - Stade 1", "value": ""},
            {"label": "Atteint - Stade 2", "value": ""},
            {"label": "Atteint - Stade 3", "value": ""},
            {"label": "Atteint - Stade 4", "value": ""},
            {"label": "Guéri - Stade 1", "value": ""},
            {"label": "Guéri - Stade 2", "value": ""},
            {"label": "Guéri - Stade 3", "value": ""},
            {"label": "Attitude", "value": ""},
            {"label": "Indemne", "value": ""},
        ],
    },
    "pulmonary-cough": {
        "field_label": "Toux pulmonaire",
        "description": "Constat toux pulmonaire par observation",
        "widget_name": "select",
        "field_order": 5,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Stade 0", "value": ""},
            {"label": "Stade 1", "value": ""},
            {"label": "Stade 2", "value": ""},
        ],
    },
    "breath-shortness": {
        "field_label": "Dyspnée",
        "description": "Constat dyspnée par observation",
        "widget_name": "select",
        "field_order": 6,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Stade 0", "value": ""},
            {"label": "Stade 1", "value": ""},
        ],
    },
    "nasal-discharge": {
        "field_label": "Jetage nasale",
        "description": "Constat dyspnée par observation",
        "widget_name": "select",
        "field_order": 6,
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "field_values": [
            {"label": "Stade 0", "value": ""},
            {"label": "Stade 1", "value": ""},
            {"label": "Stade 2", "value": ""},
        ],
    },
}

# Which datasets each field is attached to (gn_commons.cor_field_dataset).
FIELD_DATASETS = {
    "birth_year": ("CAPTURES_BOUQUETIN_TEST", "CAPTURES_TETRAS_TEST", "CAPTURES_RAPACES_TEST"),
    "death_date": ("CAPTURES_BOUQUETIN_TEST", "CAPTURES_TETRAS_TEST"),
    "feather_obs": ("CAPTURES_TETRAS_TEST"),
    "capture_type": ("CAPTURES_BOUQUETIN_TEST", "CAPTURES_TETRAS_TEST"),
    "capture_event": ("CAPTURES_BOUQUETIN_TEST", "CAPTURES_TETRAS_TEST"),
    "locality": ("CAPTURES_BOUQUETIN_TEST"),
    "weight": ("CAPTURES_BOUQUETIN_TEST", "CAPTURES_TETRAS_TEST", "CAPTURES_RAPACES_TEST"),
    "temperature": ("CAPTURES_BOUQUETIN_TEST"),
    "heart_rate": ("CAPTURES_BOUQUETIN_TEST"),
    "pregnant": ("CAPTURES_BOUQUETIN_TEST"),
    "anesthesia-context": ("CAPTURES_BOUQUETIN_TEST"),
    "anesthesia-hour": ("CAPTURES_BOUQUETIN_TEST"),
    "anesthesia-location": ("CAPTURES_BOUQUETIN_TEST"),
    "anesthesia-product": ("CAPTURES_BOUQUETIN_TEST"),
    "anesthesia-dosage": ("CAPTURES_BOUQUETIN_TEST"),
    "antidote-hour": ("CAPTURES_BOUQUETIN_TEST"),
    "antidote-product": ("CAPTURES_BOUQUETIN_TEST"),
    "antidote-dosage": ("CAPTURES_BOUQUETIN_TEST"),
    "mesures-location": ("CAPTURES_BOUQUETIN_TEST"),
    "mesures-value": ("CAPTURES_BOUQUETIN_TEST", "CAPTURES_TETRAS_TEST"),
    "population": ("CAPTURES_BOUQUETIN_TEST"),
    "subpopulation": ("CAPTURES_BOUQUETIN_TEST"),
    "body_condition": ("OCCTAX_BOUQMARQ_TEST",),
    "with_young": ("OCCTAX_BOUQMARQ_TEST",),
    "pregnant_obs": ("OCCTAX_BOUQMARQ_TEST",),
    "keratoconjunctivitis": ("OCCTAX_BOUQMARQ_TEST",),
    "pulmonary-cough": ("OCCTAX_BOUQMARQ_TEST",),
    "breath-shortness": ("OCCTAX_BOUQMARQ_TEST",),
    "nasal-discharge": ("OCCTAX_BOUQMARQ_TEST",),
}

# Objects whose support_additional_fields flag we turn on. OCCTAX_RELEVE and
# OCCTAX_DENOMBREMENT already default to true; INDIVIDUALS is our
# own object and defaults to false, so it's the only one we own the flip for.
SUPPORT_ADDITIONAL_FIELDS_OBJECTS = ("OCCTAX_RELEVE", "OCCTAX_DENOMBREMENT", "INDIVIDUALS")


def upgrade():
    # Enable additional fields for our objects
    op.execute(
        sa.text("""
            UPDATE gn_permissions.t_objects
            SET support_additional_fields = true
            WHERE code_object IN :object_codes
        """).bindparams(
            sa.bindparam("object_codes", value=SUPPORT_ADDITIONAL_FIELDS_OBJECTS, expanding=True)
        )
    )

    for field_name, field in ADDITIONAL_FIELDS.items():
        op.execute(
            sa.text("""
                INSERT INTO gn_commons.t_additional_fields (
                    field_name, field_label, required, description, id_widget,
                    quantitative, unity, field_values, exportable, field_order
                )
                SELECT
                    :field_name, :field_label, false, :description,
                    (SELECT id_widget FROM gn_commons.bib_widgets WHERE widget_name = :widget_name),
                    :quantitative, :unity, :field_values, true, :field_order
                WHERE NOT EXISTS (
                    SELECT 1 FROM gn_commons.t_additional_fields WHERE field_name = :field_name
                )
            """).bindparams(
                sa.bindparam("field_name", value=field_name),
                sa.bindparam("field_label", value=field["field_label"]),
                sa.bindparam("description", value=field["description"]),
                sa.bindparam("widget_name", value=field["widget_name"]),
                sa.bindparam("quantitative", value=field.get("quantitative", False)),
                sa.bindparam("unity", value=field.get("unity")),
                sa.bindparam(
                    "field_values",
                    value=field.get("field_values"),
                    type_=sa.dialects.postgresql.JSONB,
                ),
                sa.bindparam("field_order", value=field["field_order"]),
            )
        )

        op.execute(sa.text("""
                INSERT INTO gn_commons.cor_field_module (id_field, id_module)
                SELECT f.id_field, m.id_module
                FROM gn_commons.t_additional_fields f, gn_commons.t_modules m
                WHERE f.field_name = :field_name AND m.module_code = :module_code
            """).bindparams(field_name=field_name, module_code=field["module_code"]))

        op.execute(sa.text("""
                INSERT INTO gn_commons.cor_field_object (id_field, id_object)
                SELECT f.id_field, o.id_object
                FROM gn_commons.t_additional_fields f, gn_permissions.t_objects o
                WHERE f.field_name = :field_name AND o.code_object = :object_code
            """).bindparams(field_name=field_name, object_code=field["object_code"]))

        for shortname in FIELD_DATASETS[field_name]:
            op.execute(sa.text("""
                    INSERT INTO gn_commons.cor_field_dataset (id_field, id_dataset)
                    SELECT f.id_field, d.id_dataset
                    FROM gn_commons.t_additional_fields f, gn_meta.t_datasets d
                    WHERE f.field_name = :field_name AND d.dataset_shortname = :shortname
                """).bindparams(field_name=field_name, shortname=shortname))


def downgrade():
    # cor_field_dataset/cor_field_module/cor_field_object rows are deleted in
    # cascade with the additional fields (FKs to t_additional_fields.id_field).
    op.execute(
        sa.text(
            "DELETE FROM gn_commons.t_additional_fields WHERE field_name IN :field_names"
        ).bindparams(sa.bindparam("field_names", value=tuple(ADDITIONAL_FIELDS), expanding=True))
    )
