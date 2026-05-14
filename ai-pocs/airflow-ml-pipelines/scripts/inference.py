import requests


def run_inference(prompt):

    response = requests.get(
        "http://llama2-service:8000/infer",
        params={"prompt": prompt}
    )

    return response.json()
