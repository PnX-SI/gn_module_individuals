from datetime import datetime

import pytest
from flask import url_for, g

from pypnusershub.tests.utils import set_logged_user
from geonature.tests.utils import get_id_nomenclature
from geonature.utils.env import db

from gn_module_individuals_managment.models import TrackingDevices
from gn_module_individuals_managment.schemas import (
    TrackingDeviceDetailSchema,
    TrackingDeviceWriteSchema,
)
from gn_module_individuals_managment.utils.errors import ApiErrorCode


def _device_payload(**fields):
    """Device body with the required fields, overridden by ``fields``."""
    return {
        "id_nomenclature_device_type": get_id_nomenclature(
            nomenclature_type_mnemonique="TYPE_DISPO_SUIVI", cd_nomenclature="1"
        ),
        **fields,
    }


# ===========================================================================
# GET /devices  (list_devices)
# ===========================================================================


@pytest.mark.usefixtures("client_class", "temporary_transaction")
class TestListDevices:

    # Test unauthenticated first (no auth token set yet for the class client)
    def test_unauthenticated_returns_401(self):
        r = self.client.get(url_for("individuals.list_devices"))
        assert r.status_code == 401

    def test_forbidden_without_rights(self, users):
        set_logged_user(self.client, users["noright_user"])
        r = self.client.get(url_for("individuals.list_devices"))
        assert r.status_code == 403

    def test_without_pagination_returns_list(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices"))
        assert r.status_code == 200
        assert isinstance(r.get_json(), list)

    def test_with_pagination_returns_paginated_object(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", page=1, per_page=2))
        assert r.status_code == 200
        payload = r.get_json()
        for key in ("items", "page", "per_page", "total", "pages", "has_next", "has_prev"):
            assert key in payload, f"Clé manquante dans la réponse paginée : {key}"
        assert isinstance(payload["items"], list)

    def test_pagination_page_and_per_page(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", page=1, per_page=1))
        payload = r.get_json()
        assert len(payload["items"]) == 1
        assert payload["per_page"] == 1
        assert payload["page"] == 1

    EXPECTED_FIELDS = {
        "id_tracking_device",
        "provider_name",
        "code",
        "id_nomenclature_device_type",
        "nomenclature_device_type_name",
        "digitiser_name",
        "referer_name",
        "last_individual_equipped_name",
        "meta_create_date",
    }

    def test_item_contains_expected_fields(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", page=1, per_page=1))
        item = r.get_json()["items"][0]
        missing = self.EXPECTED_FIELDS - item.keys()
        assert not missing, f"Champs manquants dans l'item : {missing}"

    def test_filter_by_provider_name_no_match(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", provider_name="__no_match_xyz__"))
        assert r.get_json() == []

    def test_filter_by_id_referer_no_match(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", id_referer=-1))
        assert r.get_json() == []

    def test_filter_by_id_nomenclature_device_type_no_match(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", id_nomenclature_device_type=-1))
        assert r.get_json() == []

    def test_filter_by_cd_nom_no_match(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", cd_nom=-1))
        assert r.get_json() == []

    def test_filter_by_search_matches_device_label(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", search="ornitela"))
        # The DB may hold other rows also matching "ornitela": only check that our
        # fixture devices land on the right side of the filter.
        ids = {item["id_tracking_device"] for item in r.get_json()}
        assert devices[0].id_tracking_device in ids  # provider_name "Ornitela"
        assert devices[3].id_tracking_device in ids  # provider_name "Ornitela"
        assert devices[1].id_tracking_device not in ids  # provider_name "Lotek"
        assert devices[2].id_tracking_device not in ids  # provider_name "Vifly"

    def test_filter_by_search_no_match_returns_empty(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", search="__no_match_xyz__"))
        assert r.get_json() == []

    # --- available filter ---------------------------------------------

    def test_available_true_excludes_device_with_active_deployment(
        self, users, device_with_deployment, devices
    ):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", available="true"))
        ids = {item["id_tracking_device"] for item in r.get_json()}
        assert device_with_deployment.id_tracking_device not in ids
        # devices without any deployment remain available.
        assert devices[0].id_tracking_device in ids

    def test_available_false_returns_device_with_active_deployment(
        self, users, device_with_deployment
    ):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", available="false"))
        ids = {item["id_tracking_device"] for item in r.get_json()}
        assert device_with_deployment.id_tracking_device in ids

    def test_available_true_includes_device_whose_deployment_was_removed(
        self, users, device_with_deployment
    ):
        # A removal_date on the last deployment makes the device available again.
        device_with_deployment.deployments[0].removal_date = datetime(2024, 6, 1)
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", available="true"))
        ids = {item["id_tracking_device"] for item in r.get_json()}
        assert device_with_deployment.id_tracking_device in ids

    @pytest.mark.parametrize("value", ["true", "1", "yes", "y"])
    def test_available_accepts_truthy_aliases(self, users, devices, value):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", available=value))
        assert r.status_code == 200

    @pytest.mark.parametrize("value", ["false", "0", "no", "n"])
    def test_available_accepts_falsy_aliases(self, users, devices, value):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", available=value))
        assert r.status_code == 200

    def test_available_invalid_value_returns_400(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", available="not-a-bool"))
        assert r.status_code == 400

    def test_available_invalid_value_returns_structured_error(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", available="not-a-bool"))
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.INVALID_FILTER
        assert "description" in payload

    # --- sorting -----------------------------------------------------

    # PostgreSQL sorts with the DB collation, Python by code point: only compare names
    # whose order is the same for both
    FIXTURE_NAMES = {"Lotek", "Ornitela", "Vifly"}

    def test_sort_by_provider_name_asc(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", prop="provider_name", dir="asc"))
        names = [
            i["provider_name"] for i in r.get_json() if i["provider_name"] in self.FIXTURE_NAMES
        ]
        assert names == sorted(names)

    def test_sort_by_provider_name_desc(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", prop="provider_name", dir="desc"))
        names = [
            i["provider_name"] for i in r.get_json() if i["provider_name"] in self.FIXTURE_NAMES
        ]
        assert names == sorted(names, reverse=True)

    @pytest.mark.parametrize(
        "prop",
        [
            "nomenclature_device_type_name",
            "digitiser_name",
            "referer_name",
            "last_individual_equipped_name",
        ],
    )
    def test_sort_by_computed_field_does_not_error(self, users, devices, prop):
        """Regression test: these `prop` values only exist as computed schema
        fields, not as TrackingDevices model columns. Sorting on them used to
        raise AttributeError ('NoneType' object has no attribute 'desc')."""
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", prop=prop, dir="asc"))
        assert r.status_code == 200
        # The DB is shared with seed/migration data, so we only check that our
        # fixture devices are present, not that they are the only ones returned.
        returned_ids = {item["id_tracking_device"] for item in r.get_json()}
        expected_ids = {d.id_tracking_device for d in devices}
        assert expected_ids <= returned_ids

    def test_sort_unknown_prop_falls_back_without_error(self, users, devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_devices", prop="not_a_real_field"))
        assert r.status_code == 200
        returned_ids = {item["id_tracking_device"] for item in r.get_json()}
        expected_ids = {d.id_tracking_device for d in devices}
        assert expected_ids <= returned_ids

    def test_sort_tie_breaker_is_stable_across_requests(self, users, devices):
        """devices[0] and devices[3] share the same provider_name ('Ornitela'):
        the id_tracking_device tie-breaker must keep their relative order
        identical across repeated requests."""
        set_logged_user(self.client, users["admin_user"])
        url = url_for("individuals.list_devices", prop="provider_name", dir="asc")
        ids_first = [item["id_tracking_device"] for item in self.client.get(url).get_json()]
        ids_second = [item["id_tracking_device"] for item in self.client.get(url).get_json()]
        assert ids_first == ids_second


# ===========================================================================
# GET /devices/<id>  (device)
# ===========================================================================


@pytest.mark.usefixtures("client_class", "temporary_transaction")
class TestGetDevice:

    def test_unauthenticated_returns_401(self, device):
        r = self.client.get(
            url_for("individuals.device", id_tracking_device=device.id_tracking_device)
        )
        assert r.status_code == 401

    def test_forbidden_without_rights(self, users, device):
        set_logged_user(self.client, users["noright_user"])
        r = self.client.get(
            url_for("individuals.device", id_tracking_device=device.id_tracking_device)
        )
        assert r.status_code == 403

    def test_forbidden_without_scope_permission(self, users, devices):
        # self_user a le droit R mais scope=1 (ses données uniquement).
        # devices[0] appartient à admin_user (digitiseur ET référent) → 403
        set_logged_user(self.client, users["self_user"])
        r = self.client.get(
            url_for("individuals.device", id_tracking_device=devices[0].id_tracking_device)
        )
        assert r.status_code == 403

    def test_forbidden_scope_returns_structured_error(self, users, devices):
        set_logged_user(self.client, users["self_user"])
        r = self.client.get(
            url_for("individuals.device", id_tracking_device=devices[0].id_tracking_device)
        )
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.INSUFFICIENT_PERMISSIONS
        assert "description" in payload

    def test_not_found_returns_404(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.device", id_tracking_device=-1))
        assert r.status_code == 404

    def test_not_found_returns_structured_error(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.device", id_tracking_device=-1))
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.NOT_FOUND
        assert "description" in payload

    def test_returns_200_for_existing_device(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(
            url_for("individuals.device", id_tracking_device=device.id_tracking_device)
        )
        assert r.status_code == 200
        data = r.get_json()
        schema = TrackingDeviceDetailSchema()
        expected_keys = {field.data_key or name for name, field in schema.fields.items()}
        missing = expected_keys - data.keys()
        assert not missing, f"Champs manquants dans la réponse : {missing}"

    def test_payload_id_matches(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(
            url_for("individuals.device", id_tracking_device=device.id_tracking_device)
        )
        assert r.get_json()["id_tracking_device"] == device.id_tracking_device

    def test_detail_includes_deployments(self, users, device_with_deployment):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(
            url_for(
                "individuals.device",
                id_tracking_device=device_with_deployment.id_tracking_device,
            )
        )
        assert r.status_code == 200
        data = r.get_json()
        assert isinstance(data["deployments"], list)
        assert len(data["deployments"]) > 0
        assert data["deployments"][0]["individual_name"] is not None


# ===========================================================================
# POST /devices  (create_device)
# ===========================================================================


@pytest.mark.usefixtures("client_class", "temporary_transaction")
class TestCreateDevice:

    @property
    def VALID_PAYLOAD(self):
        return _device_payload(provider_name="Ornitela", code="TEST_POST_001")

    def test_unauthenticated_returns_401(self):
        r = self.client.post(url_for("individuals.create_device"), json=self.VALID_PAYLOAD)
        assert r.status_code == 401

    def test_forbidden_without_create_permission(self, users):
        set_logged_user(self.client, users["noright_user"])
        r = self.client.post(url_for("individuals.create_device"), json=self.VALID_PAYLOAD)
        assert r.status_code == 403

    def test_returns_201_with_valid_payload(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(url_for("individuals.create_device"), json=self.VALID_PAYLOAD)
        assert r.status_code == 201

    def test_response_contains_id(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(url_for("individuals.create_device"), json=self.VALID_PAYLOAD)
        payload = r.get_json()
        assert "id_tracking_device" in payload
        assert payload["id_tracking_device"] is not None

    def test_response_validates_schema(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(url_for("individuals.create_device"), json=self.VALID_PAYLOAD)
        assert r.status_code == 201
        data = r.get_json()
        expected_keys = set(TrackingDeviceWriteSchema().fields.keys())
        missing = expected_keys - data.keys()
        assert not missing, f"Champs manquants dans la réponse : {missing}"

    def test_digitiser_is_set_from_authenticated_user(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(url_for("individuals.create_device"), json=self.VALID_PAYLOAD)
        device_id = r.get_json()["id_tracking_device"]
        detail = self.client.get(
            url_for("individuals.device", id_tracking_device=device_id)
        ).get_json()
        assert detail["id_digitiser"] == users["admin_user"].id_role

    def test_empty_provider_name_returns_400(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(
            url_for("individuals.create_device"),
            json=_device_payload(provider_name="   ", code="X"),
        )
        assert r.status_code == 400

    def test_empty_code_returns_400(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(
            url_for("individuals.create_device"),
            json=_device_payload(provider_name="Ornitela", code=""),
        )
        assert r.status_code == 400

    def test_invalid_nomenclature_returns_400(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(
            url_for("individuals.create_device"),
            json={**self.VALID_PAYLOAD, "id_nomenclature_device_type": -999},
        )
        assert r.status_code == 400

    def test_invalid_referer_returns_400(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(
            url_for("individuals.create_device"),
            json={**self.VALID_PAYLOAD, "id_referer": -999},
        )
        assert r.status_code == 400

    def test_wrong_field_type_returns_400(self, users):
        """id_referer must deserialize to an int: a non-numeric string fails at
        the marshmallow schema level, before any custom @validates runs."""
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(
            url_for("individuals.create_device"),
            json={**self.VALID_PAYLOAD, "id_referer": "not-an-integer"},
        )
        assert r.status_code == 400

    def test_wrong_field_type_returns_structured_error(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(
            url_for("individuals.create_device"),
            json={**self.VALID_PAYLOAD, "id_referer": "not-an-integer"},
        )
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.VALIDATION_ERROR
        assert "description" in payload

    def test_computed_fields_in_payload_are_ignored(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(
            url_for("individuals.create_device"),
            json={
                **self.VALID_PAYLOAD,
                "nomenclature_device_type_name": "Balise GPS",
                "digitiser_name": "Test Agent",
                "referer_name": "Test Agent",
                "last_individual_equipped_name": None,
            },
        )
        assert r.status_code == 201

    def test_missing_body_returns_structured_error(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(
            url_for("individuals.create_device"),
            data="",
            content_type="application/json",
        )
        assert r.status_code == 400
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.MISSING_JSON_BODY
        assert "description" in payload

    def test_validation_error_returns_structured_error(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.post(
            url_for("individuals.create_device"),
            json=_device_payload(provider_name="   ", code="X"),
        )
        assert r.status_code == 400
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.VALIDATION_ERROR
        assert "description" in payload


# ===========================================================================
# PUT /devices/<id>  (update_device)
# ===========================================================================


@pytest.mark.usefixtures("client_class", "temporary_transaction")
class TestUpdateDevice:

    def test_unauthenticated_returns_401(self, device):
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(provider_name="X", code="Y"),
        )
        assert r.status_code == 401

    def test_forbidden_without_update_permission(self, users, device):
        set_logged_user(self.client, users["noright_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(provider_name="X", code="Y"),
        )
        assert r.status_code == 403

    def test_forbidden_without_scope_permission(self, users, devices):
        # self_user a le droit U mais scope=1 (ses données uniquement).
        # devices[0] appartient à admin_user (digitiseur ET référent) → 403
        set_logged_user(self.client, users["self_user"])
        r = self.client.put(
            url_for(
                "individuals.update_device",
                id_tracking_device=devices[0].id_tracking_device,
            ),
            json=_device_payload(provider_name="X", code="Y"),
        )
        assert r.status_code == 403

    def test_not_found_returns_404(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=-1),
            json=_device_payload(provider_name="X", code="Y"),
        )
        assert r.status_code == 404

    def test_not_found_returns_structured_error(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=-1),
            json=_device_payload(provider_name="X", code="Y"),
        )
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.NOT_FOUND
        assert "description" in payload

    def test_forbidden_scope_returns_structured_error(self, users, devices):
        set_logged_user(self.client, users["self_user"])
        r = self.client.put(
            url_for(
                "individuals.update_device",
                id_tracking_device=devices[0].id_tracking_device,
            ),
            json=_device_payload(provider_name="X", code="Y"),
        )
        assert r.status_code == 403
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.INSUFFICIENT_PERMISSIONS
        assert "description" in payload

    def test_returns_200_with_valid_payload(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(provider_name="Ornitela Updated", code="UPD_001"),
        )
        assert r.status_code == 200

    def test_response_validates_schema(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(provider_name="X", code="Y"),
        )
        assert r.status_code == 200
        data = r.get_json()
        expected_keys = set(TrackingDeviceWriteSchema().fields.keys())
        missing = expected_keys - data.keys()
        assert not missing, f"Champs manquants dans la réponse : {missing}"

    def test_response_reflects_updated_fields(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(provider_name="NewProvider", code="UPD_002"),
        )
        data = r.get_json()
        assert data["provider_name"] == "NewProvider"
        assert data["code"] == "UPD_002"

    def test_digitiser_is_set_from_authenticated_user(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(provider_name="X", code="Y"),
        )
        detail = self.client.get(
            url_for("individuals.device", id_tracking_device=device.id_tracking_device)
        ).get_json()
        assert detail["id_digitiser"] == users["admin_user"].id_role

    def test_computed_fields_in_payload_are_ignored(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(
                provider_name="X",
                code="Y",
                nomenclature_device_type_name="Balise GPS",
                digitiser_name="Test Agent",
            ),
        )
        assert r.status_code == 200

    def test_empty_provider_name_returns_400(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(provider_name="", code="X"),
        )
        assert r.status_code == 400

    def test_invalid_nomenclature_returns_400(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json={
                "provider_name": "X",
                "code": "Y",
                "id_nomenclature_device_type": -999,
            },
        )
        assert r.status_code == 400

    def test_wrong_field_type_returns_400(self, users, device):
        """id_referer must deserialize to an int: a non-numeric string fails at
        the marshmallow schema level, before any custom @validates runs."""
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(provider_name="X", code="Y", id_referer="not-an-integer"),
        )
        assert r.status_code == 400

    def test_wrong_field_type_returns_structured_error(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            json=_device_payload(provider_name="X", code="Y", id_referer="not-an-integer"),
        )
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.VALIDATION_ERROR
        assert "description" in payload

    def test_missing_body_returns_400(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            data="",
            content_type="application/json",
        )
        assert r.status_code == 400

    def test_missing_body_returns_structured_error(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.put(
            url_for("individuals.update_device", id_tracking_device=device.id_tracking_device),
            data="",
            content_type="application/json",
        )
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.MISSING_JSON_BODY
        assert "description" in payload


# ===========================================================================
# DELETE /devices/<id>  (delete_device)
# ===========================================================================


@pytest.mark.usefixtures("client_class", "temporary_transaction")
class TestDeleteDevice:

    def test_unauthenticated_returns_401(self, device):
        r = self.client.delete(
            url_for("individuals.delete_device", id_tracking_device=device.id_tracking_device)
        )
        assert r.status_code == 401

    def test_forbidden_without_delete_permission(self, users, device):
        set_logged_user(self.client, users["noright_user"])
        r = self.client.delete(
            url_for("individuals.delete_device", id_tracking_device=device.id_tracking_device)
        )
        assert r.status_code == 403

    def test_forbidden_without_scope_permission(self, users, devices):
        # self_user a le droit D mais scope=1 (ses données uniquement).
        # devices[0] appartient à admin_user (digitiseur ET référent) → 403
        set_logged_user(self.client, users["self_user"])
        r = self.client.delete(
            url_for(
                "individuals.delete_device",
                id_tracking_device=devices[0].id_tracking_device,
            )
        )
        assert r.status_code == 403

    def test_forbidden_scope_returns_structured_error(self, users, devices):
        set_logged_user(self.client, users["self_user"])
        r = self.client.delete(
            url_for(
                "individuals.delete_device",
                id_tracking_device=devices[0].id_tracking_device,
            )
        )
        assert r.status_code == 403
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.INSUFFICIENT_PERMISSIONS
        assert "description" in payload

    def test_not_found_returns_404(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.delete(url_for("individuals.delete_device", id_tracking_device=-1))
        assert r.status_code == 404

    def test_returns_204_for_existing_device(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.delete(
            url_for("individuals.delete_device", id_tracking_device=device.id_tracking_device)
        )
        assert r.status_code == 204

    def test_response_body_is_empty(self, users, device):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.delete(
            url_for("individuals.delete_device", id_tracking_device=device.id_tracking_device)
        )
        assert r.data == b""

    def test_device_no_longer_exists_after_delete(self, users, device):
        device_id = device.id_tracking_device
        set_logged_user(self.client, users["admin_user"])
        self.client.delete(url_for("individuals.delete_device", id_tracking_device=device_id))
        r = self.client.get(url_for("individuals.device", id_tracking_device=device_id))
        assert r.status_code == 404

    def test_conflict_if_device_has_deployments(self, users, device_with_deployment):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.delete(
            url_for(
                "individuals.delete_device",
                id_tracking_device=device_with_deployment.id_tracking_device,
            )
        )
        assert r.status_code == 409

    def test_not_found_returns_structured_error(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.delete(url_for("individuals.delete_device", id_tracking_device=-1))
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.NOT_FOUND
        assert "description" in payload

    def test_conflict_returns_structured_error(self, users, device_with_deployment):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.delete(
            url_for(
                "individuals.delete_device",
                id_tracking_device=device_with_deployment.id_tracking_device,
            )
        )
        payload = r.get_json()
        assert payload.get("name") == ApiErrorCode.HAS_DEPLOYMENT
        assert "description" in payload
        assert payload.get("params", {}).get("id") == device_with_deployment.id_tracking_device
        assert payload.get("params", {}).get("nb") == 1


# ===========================================================================
# GET /devices/provider_names  (list_provider_names)
# ===========================================================================


@pytest.fixture
def autocomplete_devices(users):
    names = ["Zzprov Alpha", "  Zzprov Alpha ", "Zzprov alpha", "Prefix Zzprov", "", None]
    id_type = get_id_nomenclature(
        nomenclature_type_mnemonique="TYPE_DISPO_SUIVI", cd_nomenclature="1"
    )
    with db.session.begin_nested():
        db.session.add_all(
            [
                TrackingDevices(
                    provider_name=name,
                    code=f"zzcode{i}",
                    id_nomenclature_device_type=id_type,
                    id_digitiser=users["admin_user"].id_role,
                )
                for i, name in enumerate(names)
            ]
        )
        db.session.flush()


@pytest.mark.usefixtures("client_class", "temporary_transaction")
class TestListProviderNames:

    def test_unauthenticated_returns_401(self):
        r = self.client.get(url_for("individuals.list_provider_names"))
        assert r.status_code == 401

    def test_forbidden_without_rights(self, users):
        set_logged_user(self.client, users["noright_user"])
        r = self.client.get(url_for("individuals.list_provider_names"))
        assert r.status_code == 403

    def test_returns_distinct_trimmed_values(self, users, autocomplete_devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_provider_names", search="zzprov"))
        assert r.status_code == 200
        values = r.get_json()
        # Case variants are kept so that the user sees them
        assert sorted(values) == sorted(["Zzprov Alpha", "Zzprov alpha", "Prefix Zzprov"])
        # Prefix matches come first
        assert values[-1] == "Prefix Zzprov"

    def test_empty_values_are_excluded(self, users, autocomplete_devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_provider_names", limit=100))
        assert "" not in r.get_json()
        assert None not in r.get_json()

    def test_limit(self, users, autocomplete_devices):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_provider_names", search="zzprov", limit=1))
        assert len(r.get_json()) == 1

    def test_invalid_limit_returns_400(self, users):
        set_logged_user(self.client, users["admin_user"])
        r = self.client.get(url_for("individuals.list_provider_names", limit=0))
        assert r.status_code == 400
        assert r.get_json().get("name") == ApiErrorCode.INVALID_FILTER
