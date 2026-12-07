"""Insert acquisition framework, datasets and additional fields

Individuals-samples demo data.

Standalone "individuals-samples" branch: not applied by `geonature db
autoupgrade`, run manually (or in CI) with:
    geonature db upgrade individuals-samples@head

Revision ID: smpl0001_metadata
Revises:
Create Date: 2026-09-18 00:00:00.000000

"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "smpl0001_metadata"
down_revision = None
branch_labels = ("individuals-samples",)
depends_on = ("individuals",)

AF_NAME = "Cadre d'acquisition de test Individus"

# Datasets created for the demo, keyed by their dataset_shortname.
DATASETS = {
    "CAPTURES_BOUQUETIN_TEST": {
        "dataset_name": "Captures bouquetins TEST",
        "dataset_desc": "Captures (pose de marquage, mesures) des bouquetins de test",
        "module_code": "OCCTAX",
        "collecting_method": 405,
    },
    "CAPTURES_TETRAS_TEST": {
        "dataset_name": "Captures tétras-lyre TEST",
        "dataset_desc": "Captures (pose de marquage, mesures) des tétras-lyre de test",
        "module_code": "OCCTAX",
        "collecting_method": 405,
    },
    "CAPTURES_RAPACES_TEST": {
        "dataset_name": "Captures rapaces TEST",
        "dataset_desc": "Captures (pose de marquage, mesures) de rapaces de test",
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


def upgrade():
    conn = op.get_bind()

    op.execute(sa.text("""
            INSERT INTO gn_meta.t_acquisition_frameworks (
                acquisition_framework_name, acquisition_framework_desc,
                acquisition_framework_start_date
            )
            SELECT :af_name, :af_name, CURRENT_DATE
            WHERE NOT EXISTS (
                SELECT 1 FROM gn_meta.t_acquisition_frameworks
                WHERE acquisition_framework_name = :af_name
            )
        """).bindparams(af_name=AF_NAME))

    for shortname, dataset in DATASETS.items():
        op.execute(
            sa.text("""
                INSERT INTO gn_meta.t_datasets (
                    id_acquisition_framework, dataset_name, dataset_shortname, dataset_desc,
                    marine_domain, terrestrial_domain, id_nomenclature_collecting_method, id_digitizer
                )
                SELECT
                    af.id_acquisition_framework, :dataset_name, :shortname, :dataset_desc,
                    FALSE, TRUE, :collecting_method, 4
                FROM gn_meta.t_acquisition_frameworks af
                WHERE af.acquisition_framework_name = :af_name
                    AND NOT EXISTS (
                        SELECT 1 FROM gn_meta.t_datasets WHERE dataset_shortname = :shortname
                    )
            """).bindparams(
                af_name=AF_NAME,
                shortname=shortname,
                dataset_name=dataset["dataset_name"],
                dataset_desc=dataset["dataset_desc"],
                collecting_method=dataset["collecting_method"],
            )
        )
        op.execute(sa.text("""
                INSERT INTO gn_commons.cor_module_dataset (id_module, id_dataset)
                SELECT m.id_module, d.id_dataset
                FROM gn_commons.t_modules m, gn_meta.t_datasets d
                WHERE m.module_code = :module_code AND d.dataset_shortname = :shortname
            """).bindparams(module_code=dataset["module_code"], shortname=shortname))

    # CMR_BOUQUETIN monitoring dataset: only if the CMR_BOUQUETIN sub-module
    # has been installed beforehand via ./scripts/setup_cmr_demo.sh.
    cmr_installed = conn.execute(
        sa.text(
            "SELECT EXISTS (SELECT 1 FROM gn_commons.t_modules WHERE module_code = 'CMR_BOUQUETIN')"
        )
    ).scalar()
    if cmr_installed:
        op.execute(sa.text("""
                INSERT INTO gn_meta.t_datasets (
                    id_acquisition_framework, dataset_name, dataset_shortname, dataset_desc,
                    marine_domain, terrestrial_domain, id_digitizer
                )
                SELECT
                    af.id_acquisition_framework, 'Suivi CMR bouquetins TEST', 'CMR_BOUQUETIN',
                    'Jeu de données du suivi capture-marquage-recapture des bouquetins du Parc national de la Vanoise',
                    FALSE, TRUE, 4
                FROM gn_meta.t_acquisition_frameworks af
                WHERE af.acquisition_framework_name = :af_name
                    AND NOT EXISTS (
                        SELECT 1 FROM gn_meta.t_datasets WHERE dataset_shortname = 'CMR_BOUQUETIN'
                    )
            """).bindparams(af_name=AF_NAME))
        op.execute(sa.text("""
            INSERT INTO gn_commons.cor_module_dataset (id_module, id_dataset)
            SELECT m.id_module, d.id_dataset
            FROM gn_commons.t_modules m, gn_meta.t_datasets d
            WHERE m.module_code = 'CMR_BOUQUETIN' AND d.dataset_shortname = 'CMR_BOUQUETIN'
        """))


def downgrade():
    # OCCTAX_RELEVE/OCCTAX_DENOMBREMENT support_additional_fields predates us
    # (GeoNature core default) and other data may depend on it: only revert
    # our own INDIVIDUALS object.
    op.execute(sa.text("""
        UPDATE gn_permissions.t_objects
        SET support_additional_fields = false
        WHERE code_object = 'INDIVIDUALS'
    """))

    if (
        op.get_bind()
        .execute(
            sa.text(
                "SELECT EXISTS (SELECT 1 FROM gn_commons.t_modules WHERE module_code = 'CMR_BOUQUETIN')"
            )
        )
        .scalar()
    ):
        # cor_module_dataset is deleted in cascade with the dataset.
        op.execute(
            sa.text("DELETE FROM gn_meta.t_datasets WHERE dataset_shortname = 'CMR_BOUQUETIN'")
        )

    # cor_module_dataset is deleted in cascade with each dataset.
    op.execute(
        sa.text(
            "DELETE FROM gn_meta.t_datasets WHERE dataset_shortname IN :shortnames"
        ).bindparams(sa.bindparam("shortnames", value=tuple(DATASETS), expanding=True))
    )

    op.execute(
        sa.text(
            "DELETE FROM gn_meta.t_acquisition_frameworks WHERE acquisition_framework_name = :af_name"
        ).bindparams(af_name=AF_NAME)
    )
