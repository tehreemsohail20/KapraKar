import json

with open("data/trends.json", "r") as file:
    fashion_data = json.load(file)

def get_recommendations(data):

    results = []

    for item in fashion_data:

        if (
            item["occasion"] == data.occasion
            and item["season"] == data.season
            and item["fabric"] == data.fabric
            and data.color.lower() in [c.lower() for c in item["colors"]]
        ):

            results.append(item)

    return results