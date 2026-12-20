import json
import os

NEIGHBORHOODS = [
    ("Albany Park", "North Side"),
    ("Archer Heights", "South Side"),
    ("Armour Square", "Central"),
    ("Ashburn", "South Side"),
    ("Auburn Gresham", "South Side"),
    ("Austin", "West Side"),
    ("Avalon Park", "South Side"),
    ("Avondale", "North Side"),
    ("Belmont Cragin", "North Side"),
    ("Beverly", "South Side"),
    ("Bridgeport", "Central"),
    ("Brighton Park", "South Side"),
    ("Burnside", "South Side"),
    ("Calumet Heights", "South Side"),
    ("Chatham", "South Side"),
    ("Chicago Lawn", "South Side"),
    ("Near North Side", "Central"),
    ("East Garfield Park", "West Side"),
    ("Edison Park", "North Side"),
    ("Edgewater", "North Side"),
    ("Forest Glen", "North Side"),
    ("Fuller Park", "South Side"),
    ("Gage Park", "South Side"),
    ("Garfield Ridge", "South Side"),
    ("Grand Boulevard", "Central"),
    ("Greater Grand Crossing", "South Side"),
    ("Hegewisch", "Far Southeast"),
    ("Hermosa", "North Side"),
    ("Humboldt Park", "West Side"),
    ("Hyde Park", "Central"),
    ("Irving Park", "North Side"),
    ("Jefferson Park", "North Side"),
    ("Kenwood", "Central"),
    ("Lake View", "North Side"),
    ("Lincoln Park", "North Side"),
    ("Lincoln Square", "North Side"),
    ("Logan Square", "North Side"),
    ("Lower West Side", "West Side"),
    ("McKinley Park", "South Side"),
    ("Montclare", "West Side"),
    ("Morgan Park", "South Side"),
    ("Mount Greenwood", "South Side"),
    ("Near South Side", "Central"),
    ("Near West Side", "Central"),
    ("New City", "South Side"),
    ("North Center", "North Side"),
    ("North Lawndale", "West Side"),
    ("North Park", "North Side"),
    ("Norwood Park", "North Side"),
    ("Oakland", "Central"),
    ("O'Hare", "North Side"),
    ("Portage Park", "North Side"),
    ("Pullman", "Far Southeast"),
    ("Riverdale", "Far Southeast"),
    ("Rogers Park", "North Side"),
    ("Roseland", "South Side"),
    ("South Chicago", "South Side"),
    ("South Deering", "Far Southeast"),
    ("South Lawndale", "West Side"),
    ("South Shore", "South Side"),
    ("Uptown", "North Side"),
    ("Washington Heights", "South Side"),
    ("Washington Park", "Central"),
    ("West Elsdon", "South Side"),
    ("West Englewood", "South Side"),
    ("West Garfield Park", "West Side"),
    ("West Lawn", "South Side"),
    ("West Pullman", "South Side"),
    ("West Ridge", "North Side"),
    ("West Town", "West Side"),
    ("Woodlawn", "South Side"),
    ("Douglas", "Central"),
    ("East Side", "Far Southeast"),
    ("Clearing", "South Side"),
    ("Dunning", "North Side"),
    ("Loop", "Central"),
    ("Englewood", "South Side"),
]

os.makedirs("data", exist_ok=True)

records = []
for number, (name, region) in enumerate(NEIGHBORHOODS, start=1):
    description = (
        f"{name} is one of Chicago's 77 officially defined community areas, "
        "with its own history, local landmarks, and neighborhood character."
    )
    query = f"{name.lower().replace(' ', '-')}"
    image_url = (
        f"https://loremflickr.com/800/450/chicago,neighborhood,architecture"
        f"?lock={number}"
    )

    records.append({
        "number": number,
        "name": name,
        "region": region,
        "description": description,
        "image": image_url,
        "credit": "Neighborhood photo",
        "source": f"https://www.google.com/search?q={query}+Chicago+neighborhood",
    })

with open("data/neighborhoods.json", "w", encoding="utf-8") as output:
    json.dump(records, output, ensure_ascii=False, indent=2)
