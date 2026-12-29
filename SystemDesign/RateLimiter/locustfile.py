import os

from locust import HttpUser, constant, task


class RateLimitUser(HttpUser):
    wait_time = constant(0.1)

    @task
    def call_limited_endpoint(self):
        with self.client.get(
            "/api/demo",
            headers={
                "X-API-Key": os.getenv(
                    "DEMO_API_KEY_USER_1", "local-key-user-1"
                )
            },
            catch_response=True,
        ) as response:
            if response.status_code == 429:
                response.failure("Rate limit exceeded")
            elif response.status_code != 200:
                response.failure(f"Unexpected status: {response.status_code}")