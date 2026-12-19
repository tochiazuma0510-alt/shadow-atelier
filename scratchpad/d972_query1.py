import json

with open('search/certs/d972_b4_word_key_artifact_v1_20260816.json', encoding='utf-8') as f:
    art = json.load(f)

print("artifact top keys:", list(art.keys()))
