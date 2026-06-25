import httpx

res = httpx.post(
    "http://localhost:8000/ingest",
    params={"file_path": r"C:\Users\haari\Desktop\Closed Loop Ticketing Multi-Agent system\data.csv"}
)

print("Ingest:", res.json())

res = httpx.get("http://localhost:8000/extract")
print("Records loaded:", len(res.json().get("data", [])))