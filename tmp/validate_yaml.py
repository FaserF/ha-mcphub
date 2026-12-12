import yaml

with open(".github/workflows/labeler.yml") as f:
    data = yaml.safe_load(f)

print("YAML OK")
print("jobs:", list(data.get("jobs", {}).keys()))