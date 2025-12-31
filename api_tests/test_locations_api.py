class MockResponse:
    def __init__(self, status_code, json_data):
        self.status_code = status_code
        self._json = json_data

    def json(self):
        return self._json


def get_locations():
    return MockResponse(
        200,
        [
            {
                "id": 1,
                "name": "Location A",
                "lat": 35.6892,
                "lng": 51.3890
            },
            {
                "id": 2,
                "name": "Location B",
                "lat": 35.7,
                "lng": 51.4
            }
        ]
    )


def test_get_locations_success():
    response = get_locations()

    assert response.status_code == 200
    assert len(response.json()) > 0


def test_location_schema():
    response = get_locations()
    location = response.json()[0]

    assert "id" in location
    assert "name" in location
    assert "lat" in location
    assert "lng" in location
