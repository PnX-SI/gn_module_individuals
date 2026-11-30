"""Insert additional fields for the workshop

Individuals-samples demo data.

Standalone "individuals-samples" branch: not applied by `geonature db
autoupgrade`, run manually (or in CI) with:
    geonature db upgrade individuals-samples@head

Revision ID: smpl0005_additional_data
Revises:
Create Date: 2026-12-01 00:00:00.000000

"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "smpl0005_additional_data_tmp"
down_revision = "smpl0004_monitoring"

AF_NAME = "Champs additionels bouquetins et tétras-lyre PNV à tester"

# Modules whose support_additional_fields flag we turn on.
SUPPORT_ADDITIONAL_FIELDS_MODULES = ("OCCTAX", "INDIVIDUALS_MANAGMENT")

# Objects whose support_additional_fields flag we turn on.
SUPPORT_ADDITIONAL_FIELDS_OBJECTS = ("OCCTAX_RELEVE", "OCCTAX_DENOMBREMENT", "INDIVIDUALS")


# Additional fields created for the demo,
# widget/nomenclature-free fields resolve id_widget by widget_name so they
# don't depend on the numeric id assigned to each row by GeoNature core.
ADDITIONAL_FIELDS = {
    # ------------------------------
    # INDIVIDUALS object
    # ------------------------------
    "birth-year": {
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "CAPTURES_TETRAS_TEST",
        ),
        "field_label": "Année de naissance",
        "description": "Année estimée de naissance",
        "widget_name": "number",
        "field_order": 1,
        "required": True,
    },
    "birth-date": {
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Date de naissance",
        "description": "Date estimée de naissance",
        "widget_name": "date",
        "field_order": 1,
    },
    "death-date": {
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "CAPTURES_TETRAS_TEST",
        ),
        "field_label": "Date du décès",
        "description": "Date estimée du décès",
        "widget_name": "date",
        "field_order": 2,
    },
    # ------------------------------
    # OCCTAX_RELEVE object
    # ------------------------------
    "capture-technique": {
        "object_code": "OCCTAX_RELEVE",
        "module_code": "OCCTAX",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "CAPTURES_TETRAS_TEST",
        ),
        "field_label": "Technique de capture",
        "description": "Technique utilisée pour capturer l'individu",
        "widget_name": "select",
        "field_order": 1,
        "field_values": [
            {"label": "Cage", "value": "Cage"},
            {"label": "Filet", "value": "Filet"},
            {"label": "Téléanesthésie", "value": "Téléanesthésie"},
        ],
        "required": True,
    },
    # ------------------------------
    # OCCTAX_DENOMBREMENT object
    # ------------------------------
    "weight": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "CAPTURES_TETRAS_TEST",
        ),
        "field_label": "Poids",
        "description": "Poids mesuré lors de la capture en kg",
        "widget_name": "number",
        "quantitative": True,
        "unity": "kg",
        "field_order": 2,
        "required": True,
    },
    "temperature": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Température",
        "description": "Température de l'animal",
        "widget_name": "number",
        "quantitative": True,
        "unity": "°C",
        "field_order": 3,
        "required": True,
    },
    "heart-rate": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Fréquence cardiaque",
        "description": "Fréquence cardiaque en bpm",
        "widget_name": "number",
        "quantitative": True,
        "unity": "bpm",
        "field_order": 4,
        "required": True,
    },
    "pregnant": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "OCCTAX_BOUQMARQ_TEST",
        ),
        "field_label": "Gestation",
        "description": "Résultat de l'échographie ou de la palpation",
        "widget_name": "radio",
        "field_order": 5,
        "field_values": [
            {"label": "Oui", "value": "true"},
            {"label": "Non", "value": "false"},
        ],
    },
    "injection-anesthesia-location": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Anesthésie - localisation",
        "description": "Localisation de l'injection",
        "widget_name": "text",
        "field_order": 6,
        "required": True,
    },
    # "injection-anesthesia": {
    #     "object_code": "OCCTAX_DENOMBREMENT",
    #     "module_code": "OCCTAX",
    #     "datasets": ("CAPTURES_BOUQUETIN_TEST",),
    #     "field_label": "Injection - Antidote",
    #     "description": "Informations sur l'injection de l'anesthésiant",
    #     "widget_name": "array",
    #     "field_order": 6,
    #     "field_values": [
    #         {"type": "col","code": "product", "label": "Produit/Molécule", "description": "Nom du produit injecté"},
    #         {"type": "col","code": "injection-type", "label": "Type d'injection", "description":" Type d'injection (intra-musculaire, sous-cutanée, intraveineuse, etc.)"},
    #         {"type": "col","code": "quantity", "label": "Posologie", "description": "Quantité injectée"},
    #         {"type": "col","code": "unit", "label": "Unité", "description": "Unité de la quantité injectée"},
    #         {"type": "col","code": "hour", "label": "Heure d'injection", "description": "Heure à laquelle l'injection a été réalisée"},
    #         {"type": "row","code": "injection-1", "label": "Injection 1", "description": "1ère injection réalisée"},
    #         {"type": "row","code": "injection-2", "label": "Injection 2", "description": "2ème injection réalisée"},
    #         {"type": "row","code": "injection-3", "label": "Injection 3", "description": "3ème injection réalisée"},
    #     ],
    #     "required": True,
    # },
    # "injection-antidote": {
    #     "object_code": "OCCTAX_DENOMBREMENT",
    #     "module_code": "OCCTAX",
    #     "datasets": ("CAPTURES_BOUQUETIN_TEST",),
    #     "field_label": "Injection - Antidote",
    #     "description": "Informations sur l'injection de l'antidote",
    #     "widget_name": "array",
    #     "field_order": 7,
    #     "field_values": [
    #         {"type": "col","code": "product", "label": "Produit/Molécule", "description": "Nom du produit injecté"},
    #         {"type": "col","code": "injection-type", "label": "Type d'injection", "description":" Type d'injection (intra-musculaire, sous-cutanée, intraveineuse, etc.)"},
    #         {"type": "col","code": "quantity", "label": "Posologie", "description": "Quantité injectée"},
    #         {"type": "col","code": "unit", "label": "Unité", "description": "Unité de la quantité injectée"},
    #         {"type": "col","code": "hour", "label": "Heure d'injection", "description": "Heure à laquelle l'injection a été réalisée"},
    #         {"type": "row","code": "injection-1", "label": "Injection 1", "description": "1ère injection réalisée"},
    #         {"type": "row","code": "injection-2", "label": "Injection 2", "description": "2ème injection réalisée"},
    #         {"type": "row","code": "injection-3", "label": "Injection 3", "description": "3ème injection réalisée"},
    #     ],
    #     "required": True,
    # },
    "injection-observations": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Injection - Observations",
        "description": "Nombre de tirs, Distance tir, informations diverses sur les injections",
        "widget_name": "textarea",
        "field_order": 8,
    },
    "biometrics-horn-side": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Biométrie - Corne Droite ou gauche",
        "description": "Sélection de la corne mesurée",
        "widget_name": "select",
        "field_order": 9,
        "field_values": [
            {"label": "Droite", "value": "right"},
            {"label": "Gauche", "value": "left"},
        ],
        "required": True,
    },
    # "biometrics-horn": {
    #     "object_code": "OCCTAX_DENOMBREMENT",
    #     "module_code": "OCCTAX",
    #     "datasets": ("CAPTURES_BOUQUETIN_TEST",),
    #     "field_label": "Biométrie - Corne",
    #     "description": "Mesures de la corne en cm",
    #     "widget_name": "array",
    #     "field_order": 10,
    #     "field_values": [
    #         {"type": "col","code": "circumference", "Circonférence": "Total", "description": "Circonférence de la base de la corne en cm"},
    #         {"type": "col","code": "total", "label": "Total", "description": "Distance totale de la corne en cm"},
    #         {"type": "col","code": "ring-1", "label": "Anneau 1", "description": "Distance de l'anneau 1 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-2", "label": "Anneau 2", "description": "Distance de l'anneau 2 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-3", "label": "Anneau 3", "description": "Distance de l'anneau 3 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-4", "label": "Anneau 4", "description": "Distance de l'anneau 4 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-5", "label": "Anneau 5", "description": "Distance de l'anneau 5 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-6", "label": "Anneau 6", "description": "Distance de l'anneau 6 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-7", "label": "Anneau 7", "description": "Distance de l'anneau 7 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-8", "label": "Anneau 8", "description": "Distance de l'anneau 8 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-9", "label": "Anneau 9", "description": "Distance de l'anneau 9 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-10", "label": "Anneau 10", "description": "Distance de l'anneau 10 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-11", "label": "Anneau 11", "description": "Distance de l'anneau 11 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-12", "label": "Anneau 12", "description": "Distance de l'anneau 12 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-13", "label": "Anneau 13", "description": "Distance de l'anneau 13 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-14", "label": "Anneau 14", "description": "Distance de l'anneau 14 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-15", "label": "Anneau 15", "description": "Distance de l'anneau 15 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-16", "label": "Anneau 16", "description": "Distance de l'anneau 16 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-17", "label": "Anneau 17", "description": "Distance de l'anneau 17 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-18", "label": "Anneau 18", "description": "Distance de l'anneau 18 à la base de la corne en cm"},
    #         {"type": "row","code": "front", "label": "Avant", "description": "Dimension prise sur l'avant de la corne"},
    #         {"type": "row","code": "back", "label": "Arrière", "description": "Dimension prise sur l'arrière de la corne"},
    #         {"type": "row","code": "side", "label": "Latérale", "description": "Dimension prise sur le côté de la corne"},
    #     ],
    #     "required": True,
    # },
    "biometrics-chest": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Biométrie - Poitrine",
        "description": "Circonférence au niveau de la poitrine en cm",
        "widget_name": "number",
        "quantitative": True,
        "field_order": 11,
        "unity": "cm",
        "required": True,
    },
    "biometrics-metatarsal": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Biométrie - Métatarse",
        "description": "Longueur du métatarse en cm",
        "widget_name": "number",
        "quantitative": True,
        "field_order": 12,
        "unity": "cm",
        "required": True,
    },
    "sanitary-warning": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": (
            "OCCTAX_BOUQUETIN_TEST",
            "OCCTAX_TETRAS_TEST",
        ),
        "field_label": "Alerte sanitaire",
        "description": "Décrire tout comportement ou symptôme anormal observé sur l'individu",
        "widget_name": "text",
        "field_order": 1,
    },
    "with-young": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("OCCTAX_BOUQUETIN_TEST",),
        "field_label": "Femelle suitée",
        "description": "Présence d'un jeune accompagnant la femelle",
        "widget_name": "select",
        "field_order": 2,
        "field_values": [
            {"label": "Certain", "value": ""},
            {"label": "Probable", "value": ""},
            {"label": "Possible", "value": ""},
            {"label": "Absence", "value": ""},
        ],
    },
}


def upgrade():
    # Enable additional fields for our modules
    op.execute(
        sa.text("""
            UPDATE gn_commons.t_modules
            SET support_additional_fields = true
            WHERE module_code IN :modules_code
        """).bindparams(
            sa.bindparam("modules_code", value=SUPPORT_ADDITIONAL_FIELDS_MODULES, expanding=True)
        )
    )

    # Enable additional fields for our objects
    op.execute(
        sa.text("""
            UPDATE gn_permissions.t_objects
            SET support_additional_fields = true
            WHERE code_object IN :objects_code
        """).bindparams(
            sa.bindparam("objects_code", value=SUPPORT_ADDITIONAL_FIELDS_OBJECTS, expanding=True)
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
                    :field_name, :field_label, :required, :description,
                    (SELECT id_widget FROM gn_commons.bib_widgets WHERE widget_name = :widget_name),
                    :quantitative, :unity, :field_values, true, :field_order
                WHERE NOT EXISTS (
                    SELECT 1 FROM gn_commons.t_additional_fields WHERE field_name = :field_name
                )
            """).bindparams(
                sa.bindparam("field_name", value=field_name),
                sa.bindparam("field_label", value=field["field_label"]),
                sa.bindparam("required", value=field.get("required", False)),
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

        for dataset in field["datasets"]:
            op.execute(sa.text("""
                    INSERT INTO gn_commons.cor_field_dataset (id_field, id_dataset)
                    SELECT f.id_field, d.id_dataset
                    FROM gn_commons.t_additional_fields f, gn_meta.t_datasets d
                    WHERE f.field_name = :field_name AND d.dataset_shortname = :dataset
                """).bindparams(field_name=field_name, dataset=dataset))


def downgrade():
    # cor_field_dataset/cor_field_module/cor_field_object rows are deleted in
    # cascade with the additional fields (FKs to t_additional_fields.id_field).
    op.execute(
        sa.text(
            "DELETE FROM gn_commons.t_additional_fields WHERE field_name IN :field_names"
        ).bindparams(sa.bindparam("field_names", value=tuple(ADDITIONAL_FIELDS), expanding=True))
    )

    # OCCTAX_RELEVE/OCCTAX_DENOMBREMENT support_additional_fields predates us
    # (GeoNature core default) and other data may depend on it: only revert
    # our own INDIVIDUALS object and module.
    op.execute(sa.text("""
            UPDATE gn_permissions.t_objects
            SET support_additional_fields = false
            WHERE code_object = 'INDIVIDUALS'
        """))

    op.execute(sa.text("""
            UPDATE gn_commons.t_modules
            SET support_additional_fields = false
            WHERE module_code = 'INDIVIDUALS'
        """))

"""Insert additional fields for the workshop

Individuals-samples demo data.

Standalone "individuals-samples" branch: not applied by `geonature db
autoupgrade`, run manually (or in CI) with:
    geonature db upgrade individuals-samples@head

Revision ID: smpl0005_additional_data
Revises:
Create Date: 2026-12-01 00:00:00.000000

"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "smpl0005_additional_data_tmp"
down_revision = "smpl0004_monitoring"

AF_NAME = "Champs additionels bouquetins et tétras-lyre PNV à tester"

# Modules whose support_additional_fields flag we turn on.
SUPPORT_ADDITIONAL_FIELDS_MODULES = ("OCCTAX", "INDIVIDUALS")

# Objects whose support_additional_fields flag we turn on.
SUPPORT_ADDITIONAL_FIELDS_OBJECTS = ("OCCTAX_RELEVE", "OCCTAX_DENOMBREMENT", "INDIVIDUALS")


# Additional fields created for the demo,
# widget/nomenclature-free fields resolve id_widget by widget_name so they
# don't depend on the numeric id assigned to each row by GeoNature core.
ADDITIONAL_FIELDS = {
    # ------------------------------
    # INDIVIDUALS object
    # ------------------------------
    "birth-year": {
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "CAPTURES_TETRAS_TEST",
        ),
        "field_label": "Année de naissance",
        "description": "Année estimée de naissance",
        "widget_name": "number",
        "field_order": 1,
        "required": True,
    },
    "birth-date": {
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Date de naissance",
        "description": "Date estimée de naissance",
        "widget_name": "date",
        "field_order": 1,
    },
    "death-date": {
        "object_code": "INDIVIDUALS",
        "module_code": "INDIVIDUALS",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "CAPTURES_TETRAS_TEST",
        ),
        "field_label": "Date du décès",
        "description": "Date estimée du décès",
        "widget_name": "date",
        "field_order": 2,
    },
    # ------------------------------
    # OCCTAX_RELEVE object
    # ------------------------------
    "capture-technique": {
        "object_code": "OCCTAX_RELEVE",
        "module_code": "OCCTAX",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "CAPTURES_TETRAS_TEST",
        ),
        "field_label": "Technique de capture",
        "description": "Technique utilisée pour capturer l'individu",
        "widget_name": "select",
        "field_order": 1,
        "field_values": [
            {"label": "Cage", "value": "Cage"},
            {"label": "Filet", "value": "Filet"},
            {"label": "Téléanesthésie", "value": "Téléanesthésie"},
        ],
        "required": True,
    },
    # ------------------------------
    # OCCTAX_DENOMBREMENT object
    # ------------------------------
    "weight": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "CAPTURES_TETRAS_TEST",
        ),
        "field_label": "Poids",
        "description": "Poids mesuré lors de la capture en kg",
        "widget_name": "number",
        "quantitative": True,
        "unity": "kg",
        "field_order": 2,
        "required": True,
    },
    "temperature": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Température",
        "description": "Température de l'animal",
        "widget_name": "number",
        "quantitative": True,
        "unity": "°C",
        "field_order": 3,
        "required": True,
    },
    "heart-rate": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Fréquence cardiaque",
        "description": "Fréquence cardiaque en bpm",
        "widget_name": "number",
        "quantitative": True,
        "unity": "bpm",
        "field_order": 4,
        "required": True,
    },
    "pregnant": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": (
            "CAPTURES_BOUQUETIN_TEST",
            "OCCTAX_BOUQMARQ_TEST",
        ),
        "field_label": "Gestation",
        "description": "Résultat de l'échographie ou de la palpation",
        "widget_name": "radio",
        "field_order": 5,
        "field_values": [
            {"label": "Oui", "value": "true"},
            {"label": "Non", "value": "false"},
        ],
    },
    "injection-anesthesia-location": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Anesthésie - localisation",
        "description": "Localisation de l'injection",
        "widget_name": "text",
        "field_order": 6,
        "required": True,
    },
    # "injection-anesthesia": {
    #     "object_code": "OCCTAX_DENOMBREMENT",
    #     "module_code": "OCCTAX",
    #     "datasets": ("CAPTURES_BOUQUETIN_TEST",),
    #     "field_label": "Injection - Antidote",
    #     "description": "Informations sur l'injection de l'anesthésiant",
    #     "widget_name": "array",
    #     "field_order": 6,
    #     "field_values": [
    #         {"type": "col","code": "product", "label": "Produit/Molécule", "description": "Nom du produit injecté"},
    #         {"type": "col","code": "injection-type", "label": "Type d'injection", "description":" Type d'injection (intra-musculaire, sous-cutanée, intraveineuse, etc.)"},
    #         {"type": "col","code": "quantity", "label": "Posologie", "description": "Quantité injectée"},
    #         {"type": "col","code": "unit", "label": "Unité", "description": "Unité de la quantité injectée"},
    #         {"type": "col","code": "hour", "label": "Heure d'injection", "description": "Heure à laquelle l'injection a été réalisée"},
    #         {"type": "row","code": "injection-1", "label": "Injection 1", "description": "1ère injection réalisée"},
    #         {"type": "row","code": "injection-2", "label": "Injection 2", "description": "2ème injection réalisée"},
    #         {"type": "row","code": "injection-3", "label": "Injection 3", "description": "3ème injection réalisée"},
    #     ],
    #     "required": True,
    # },
    # "injection-antidote": {
    #     "object_code": "OCCTAX_DENOMBREMENT",
    #     "module_code": "OCCTAX",
    #     "datasets": ("CAPTURES_BOUQUETIN_TEST",),
    #     "field_label": "Injection - Antidote",
    #     "description": "Informations sur l'injection de l'antidote",
    #     "widget_name": "array",
    #     "field_order": 7,
    #     "field_values": [
    #         {"type": "col","code": "product", "label": "Produit/Molécule", "description": "Nom du produit injecté"},
    #         {"type": "col","code": "injection-type", "label": "Type d'injection", "description":" Type d'injection (intra-musculaire, sous-cutanée, intraveineuse, etc.)"},
    #         {"type": "col","code": "quantity", "label": "Posologie", "description": "Quantité injectée"},
    #         {"type": "col","code": "unit", "label": "Unité", "description": "Unité de la quantité injectée"},
    #         {"type": "col","code": "hour", "label": "Heure d'injection", "description": "Heure à laquelle l'injection a été réalisée"},
    #         {"type": "row","code": "injection-1", "label": "Injection 1", "description": "1ère injection réalisée"},
    #         {"type": "row","code": "injection-2", "label": "Injection 2", "description": "2ème injection réalisée"},
    #         {"type": "row","code": "injection-3", "label": "Injection 3", "description": "3ème injection réalisée"},
    #     ],
    #     "required": True,
    # },
    "injection-observations": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Injection - Observations",
        "description": "Nombre de tirs, Distance tir, informations diverses sur les injections",
        "widget_name": "textarea",
        "field_order": 8,
    },
    "biometrics-horn-side": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Biométrie - Corne Droite ou gauche",
        "description": "Sélection de la corne mesurée",
        "widget_name": "select",
        "field_order": 9,
        "field_values": [
            {"label": "Droite", "value": "right"},
            {"label": "Gauche", "value": "left"},
        ],
        "required": True,
    },
    # "biometrics-horn": {
    #     "object_code": "OCCTAX_DENOMBREMENT",
    #     "module_code": "OCCTAX",
    #     "datasets": ("CAPTURES_BOUQUETIN_TEST",),
    #     "field_label": "Biométrie - Corne",
    #     "description": "Mesures de la corne en cm",
    #     "widget_name": "array",
    #     "field_order": 10,
    #     "field_values": [
    #         {"type": "col","code": "circumference", "Circonférence": "Total", "description": "Circonférence de la base de la corne en cm"},
    #         {"type": "col","code": "total", "label": "Total", "description": "Distance totale de la corne en cm"},
    #         {"type": "col","code": "ring-1", "label": "Anneau 1", "description": "Distance de l'anneau 1 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-2", "label": "Anneau 2", "description": "Distance de l'anneau 2 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-3", "label": "Anneau 3", "description": "Distance de l'anneau 3 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-4", "label": "Anneau 4", "description": "Distance de l'anneau 4 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-5", "label": "Anneau 5", "description": "Distance de l'anneau 5 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-6", "label": "Anneau 6", "description": "Distance de l'anneau 6 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-7", "label": "Anneau 7", "description": "Distance de l'anneau 7 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-8", "label": "Anneau 8", "description": "Distance de l'anneau 8 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-9", "label": "Anneau 9", "description": "Distance de l'anneau 9 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-10", "label": "Anneau 10", "description": "Distance de l'anneau 10 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-11", "label": "Anneau 11", "description": "Distance de l'anneau 11 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-12", "label": "Anneau 12", "description": "Distance de l'anneau 12 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-13", "label": "Anneau 13", "description": "Distance de l'anneau 13 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-14", "label": "Anneau 14", "description": "Distance de l'anneau 14 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-15", "label": "Anneau 15", "description": "Distance de l'anneau 15 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-16", "label": "Anneau 16", "description": "Distance de l'anneau 16 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-17", "label": "Anneau 17", "description": "Distance de l'anneau 17 à la base de la corne en cm"},
    #         {"type": "col","code": "ring-18", "label": "Anneau 18", "description": "Distance de l'anneau 18 à la base de la corne en cm"},
    #         {"type": "row","code": "front", "label": "Avant", "description": "Dimension prise sur l'avant de la corne"},
    #         {"type": "row","code": "back", "label": "Arrière", "description": "Dimension prise sur l'arrière de la corne"},
    #         {"type": "row","code": "side", "label": "Latérale", "description": "Dimension prise sur le côté de la corne"},
    #     ],
    #     "required": True,
    # },
    "biometrics-chest": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Biométrie - Poitrine",
        "description": "Circonférence au niveau de la poitrine en cm",
        "widget_name": "number",
        "quantitative": True,
        "field_order": 11,
        "unity": "cm",
        "required": True,
    },
    "biometrics-metatarsal": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("CAPTURES_BOUQUETIN_TEST",),
        "field_label": "Biométrie - Métatarse",
        "description": "Longueur du métatarse en cm",
        "widget_name": "number",
        "quantitative": True,
        "field_order": 12,
        "unity": "cm",
        "required": True,
    },
    "sanitary-warning": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": (
            "OCCTAX_BOUQUETIN_TEST",
            "OCCTAX_TETRAS_TEST",
        ),
        "field_label": "Alerte sanitaire",
        "description": "Décrire tout comportement ou symptôme anormal observé sur l'individu",
        "widget_name": "text",
        "field_order": 1,
    },
    "with-young": {
        "object_code": "OCCTAX_DENOMBREMENT",
        "module_code": "OCCTAX",
        "datasets": ("OCCTAX_BOUQUETIN_TEST",),
        "field_label": "Femelle suitée",
        "description": "Présence d'un jeune accompagnant la femelle",
        "widget_name": "select",
        "field_order": 2,
        "field_values": [
            {"label": "Certain", "value": ""},
            {"label": "Probable", "value": ""},
            {"label": "Possible", "value": ""},
            {"label": "Absence", "value": ""},
        ],
    },
}


def upgrade():
    # Enable additional fields for our modules
    op.execute(
        sa.text("""
            UPDATE gn_commons.t_modules
            SET support_additional_fields = true
            WHERE module_code IN :modules_code
        """).bindparams(
            sa.bindparam("modules_code", value=SUPPORT_ADDITIONAL_FIELDS_MODULES, expanding=True)
        )
    )

    # Enable additional fields for our objects
    op.execute(
        sa.text("""
            UPDATE gn_permissions.t_objects
            SET support_additional_fields = true
            WHERE code_object IN :objects_code
        """).bindparams(
            sa.bindparam("objects_code", value=SUPPORT_ADDITIONAL_FIELDS_OBJECTS, expanding=True)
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
                    :field_name, :field_label, :required, :description,
                    (SELECT id_widget FROM gn_commons.bib_widgets WHERE widget_name = :widget_name),
                    :quantitative, :unity, :field_values, true, :field_order
                WHERE NOT EXISTS (
                    SELECT 1 FROM gn_commons.t_additional_fields WHERE field_name = :field_name
                )
            """).bindparams(
                sa.bindparam("field_name", value=field_name),
                sa.bindparam("field_label", value=field["field_label"]),
                sa.bindparam("required", value=field.get("required", False)),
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

        for dataset in field["datasets"]:
            op.execute(sa.text("""
                    INSERT INTO gn_commons.cor_field_dataset (id_field, id_dataset)
                    SELECT f.id_field, d.id_dataset
                    FROM gn_commons.t_additional_fields f, gn_meta.t_datasets d
                    WHERE f.field_name = :field_name AND d.dataset_shortname = :dataset
                """).bindparams(field_name=field_name, dataset=dataset))


def downgrade():
    # cor_field_dataset/cor_field_module/cor_field_object rows are deleted in
    # cascade with the additional fields (FKs to t_additional_fields.id_field).
    op.execute(
        sa.text(
            "DELETE FROM gn_commons.t_additional_fields WHERE field_name IN :field_names"
        ).bindparams(sa.bindparam("field_names", value=tuple(ADDITIONAL_FIELDS), expanding=True))
    )

    # OCCTAX_RELEVE/OCCTAX_DENOMBREMENT support_additional_fields predates us
    # (GeoNature core default) and other data may depend on it: only revert
    # our own INDIVIDUALS object and module.
    op.execute(sa.text("""
            UPDATE gn_permissions.t_objects
            SET support_additional_fields = false
            WHERE code_object = 'INDIVIDUALS'
        """))

    op.execute(sa.text("""
            UPDATE gn_commons.t_modules
            SET support_additional_fields = false
            WHERE module_code = 'INDIVIDUALS'
        """))
