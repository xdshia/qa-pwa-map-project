from locust import HttpUser, task, between

class MapApiUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def get_locations(self):
        self.client.get("/api/locations")
