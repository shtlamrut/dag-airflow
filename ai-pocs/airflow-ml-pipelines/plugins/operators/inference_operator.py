from airflow.models import BaseOperator
from airflow.utils.decorators import apply_defaults
import requests


class InferenceOperator(BaseOperator):

    @apply_defaults
    def __init__(self, endpoint, prompt, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.endpoint = endpoint
        self.prompt = prompt

    def execute(self, context):

        response = requests.get(
            self.endpoint,
            params={"prompt": self.prompt}
        )

        print(response.json())
