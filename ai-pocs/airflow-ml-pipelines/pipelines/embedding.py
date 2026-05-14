import random

def generate_embeddings(data):
    return {d: [random.random() for _ in range(5)] for d in data}