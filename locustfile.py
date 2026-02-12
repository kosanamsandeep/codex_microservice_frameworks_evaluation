from locust import HttpUser, task, between, LoadTestShape


class WorkUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task(5)
    def work(self):
        self.client.post(
            "/work",
            json={"input": "load-test", "iterations": 2000},
            name="/work",
        )

    @task(1)
    def health(self):
        self.client.get("/health", name="/health")


class StepLoadShape(LoadTestShape):
    step_users = 10
    step_time = 30
    max_users = 1000
    spawn_rate = 10

    def tick(self):
        run_time = self.get_run_time()
        if run_time < 0:
            return None

        step = int(run_time // self.step_time) + 1
        target_users = step * self.step_users

        if target_users > self.max_users:
            return None

        return (target_users, self.spawn_rate)
