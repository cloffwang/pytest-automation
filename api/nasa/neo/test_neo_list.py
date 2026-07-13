import requests
import pytest
import allure
import json

@pytest.mark.in_dev
@pytest.mark.parametrize("start_date, end_date", [
    ("2026-06-01", "2026-06-07")
])
@allure.title("Get neo list, base test")
def test_list_neo(api_base_url, nasa_api_key, neo_api_path, start_date, end_date, sanitize_api_key):
    with allure.step("make api calls"):
        url = api_base_url + neo_api_path + "/feed"
        params = {
            "api_key": nasa_api_key,
            "start_date": start_date,
            "end_date": end_date,
        }

        response = requests.get(url, params=params)

        allure.attach(
            sanitize_api_key(response.text, nasa_api_key),
            name="response body",
            attachment_type=allure.attachment_type.JSON
        )

    with allure.step("Check status code"):
        actual_status_code = response.status_code
        assert actual_status_code == 200, f"Expecting status code is 200, got ${actual_status_code} instead."
        allure.attach(
            str(actual_status_code),
            name="status code",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("Check body of neo list, to see if 'near_earth_objects' exists"):
        json_body = response.json()
        expected_key = 'near_earth_objects'
        assert expected_key in json_body, f"Can't find '${expected_key}' in response body"

        allure.attach(
            json.dumps(json_body[expected_key]),
            name="response body",
            attachment_type=allure.attachment_type.JSON
        )
        

    