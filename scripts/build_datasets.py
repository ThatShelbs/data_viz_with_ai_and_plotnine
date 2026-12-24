# Rebuilds every file in datasets/ as both .csv and .parquet.
# Run from the repo root:  uv run python scripts/build_datasets.py
#
# Sources
#   plotnine.data package ........ old_faithful, mammal_sleep, diamonds, meat_production
#   FiveThirtyEight GitHub ....... bob_ross (CC BY 4.0)
#   NYC Open Data ................ squirrels (2018 Central Park Squirrel Census)
#   National Park Service ........ park_visits (U.S. government, public domain)
#   Our World in Data ............ kyoto_blossoms (CC BY 4.0, data by Yasuyuki Aono)
#   datasauRus GitHub ............ datasaurus (MIT)
#   Hand-typed snapshot .......... python_viz_libraries (GitHub stars + pypistats.org downloads)
#   Synthetic (made up here) ..... plant_shop

import urllib.request
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd
import plotnine.data as pdata

OUT = "datasets/"


def save(df, name):
    df.to_csv(OUT + name + ".csv", index=False)
    df.to_parquet(OUT + name + ".parquet", index=False)
    print(f"{name:<21} {len(df):>6} rows  {list(df.columns)}")


# --- Old Faithful: 272 eruptions and the wait until the next one -------------
faithful = pdata.faithful.rename(columns={"eruptions": "eruption_min", "waiting": "waiting_min"})
save(faithful, "old_faithful")

# --- Mammal sleep: how long 83 mammals sleep each day ------------------------
sleep = pdata.msleep.rename(columns={"sleep_total": "sleep_hours", "bodywt": "body_kg", "vore": "diet"})
diets = {"carni": "Meat", "herbi": "Plants", "omni": "Everything", "insecti": "Insects"}
sleep["diet"] = sleep["diet"].astype(object).map(diets)
save(sleep[["name", "diet", "order", "sleep_hours", "body_kg"]], "mammal_sleep")

# --- Diamonds: price and quality of 53,940 round-cut diamonds ----------------
save(pdata.diamonds[["carat", "cut", "color", "clarity", "price"]], "diamonds")

# --- Meat: U.S. production by year, in billions of pounds --------------------
meat = pdata.meat.melt(id_vars="date", var_name="meat", value_name="million_lb")
meat["year"] = pd.to_datetime(meat["date"]).dt.year
names = {"beef": "Beef", "pork": "Pork", "broilers": "Chicken", "turkey": "Turkey"}
meat = meat[meat["meat"].isin(names) & (meat["year"] >= 1960)]
meat["meat"] = meat["meat"].map(names)
meat = meat.groupby(["year", "meat"], as_index=False)["million_lb"].sum()
meat["billion_lb"] = (meat["million_lb"] / 1000).round(3)
save(meat[["year", "meat", "billion_lb"]], "meat_production")

# --- Bob Ross: what showed up in each episode of The Joy of Painting ---------
ross = pd.read_csv(
    "https://raw.githubusercontent.com/fivethirtyeight/data/master/bob-ross/elements-by-episode.csv"
)
elements = {
    "TREE": "Tree", "CLOUDS": "Clouds", "MOUNTAIN": "Mountain", "LAKE": "Lake", "GRASS": "Grass",
    "RIVER": "River", "BUSHES": "Bushes", "SNOW": "Snow", "CABIN": "Cabin", "SUN": "Sun",
    "WATERFALL": "Waterfall", "OCEAN": "Ocean", "FENCE": "Fence", "FOG": "Fog", "BARN": "Barn",
    "FLOWERS": "Flowers", "BRIDGE": "Bridge", "PERSON": "Person",
}
ross = ross.melt(id_vars=["EPISODE", "TITLE"], value_vars=list(elements), var_name="element")
ross = ross[ross["value"] == 1]
ross["element"] = ross["element"].map(elements)
ross["TITLE"] = ross["TITLE"].str.strip('"').str.title().str.replace("'S", "'s").str.replace("Mckinley", "McKinley")
ross = ross.rename(columns={"EPISODE": "episode", "TITLE": "title"}).sort_values(["episode", "element"])
save(ross[["episode", "title", "element"]], "bob_ross")

# --- Squirrels: 3,023 sightings in Central Park, October 2018 ----------------
squirrels = pd.read_csv("https://data.cityofnewyork.us/resource/vfnx-vebw.csv?$limit=5000")
squirrels = squirrels.rename(columns={
    "x": "longitude", "y": "latitude", "unique_squirrel_id": "squirrel_id", "primary_fur_color": "fur",
})
squirrels["date"] = pd.to_datetime(squirrels["date"].astype(str), format="%m%d%Y")
squirrels["age"] = squirrels["age"].where(squirrels["age"].isin(["Adult", "Juvenile"]))
columns = ["squirrel_id", "date", "shift", "longitude", "latitude", "age", "fur", "location", "running",
           "chasing", "climbing", "eating", "foraging", "approaches", "indifferent", "runs_from"]
save(squirrels[columns].sort_values("squirrel_id"), "squirrels")

# --- National parks: recreation visits to 63 parks by month, 1979 to 2025 ----
# Straight from the source, gaps included: some parks start after 1979, and a few have
# missing years or years of all zeros (Katmai 1995, American Samoa 2003).
codes = ("ACAD ARCH BADL BIBE BISC BLCA BRCA CANY CARE CAVE CHIS CONG CRLA CUVA DEVA DENA DRTO EVER GAAR JEFF "
         "GLAC GLBA GRCA GRTE GRBA GRSA GRSM GUMO HALE HAVO HOSP INDU ISRO JOTR KATM KEFJ KICA KOVA LACL LAVO "
         "MACA MEVE MORA NERI NOCA NPSA OLYM PEFO PINN REDW ROMO SAGU SEQU SHEN THRO VIIS VOYA WHSA WICA WRST "
         "YELL YOSE ZION").split()
rows = []
for start in range(1979, 2026, 8):
    url = ("https://irmaservices.nps.gov/v3/rest/stats/visitation?unitCodes=" + ",".join(codes)
           + f"&startMonth=01&startYear={start}&endMonth=12&endYear={min(start + 7, 2025)}")
    tree = ET.fromstring(urllib.request.urlopen(url, timeout=90).read())
    rows += [{field.tag.split("}")[1]: field.text for field in record} for record in tree]
parks = pd.DataFrame(rows).rename(columns={
    "UnitName": "park", "Year": "year", "Month": "month", "RecreationVisitors": "visits",
})
parks["park"] = parks["park"].str.replace(r" (NP & PRES|NP|N\.P\.).*$", "", regex=True)
parks = parks.astype({"year": int, "month": int, "visits": int})
save(parks[["park", "year", "month", "visits"]].sort_values(["park", "year", "month"]), "park_visits")

# --- Kyoto: the day cherry blossoms peaked, going back to the year 812 -------
kyoto = pd.read_csv(
    "https://ourworldindata.org/grapher/date-of-the-peak-cherry-tree-blossom-in-kyoto.csv",
    storage_options={"User-Agent": "Mozilla/5.0"},  # the site turns away Python's default name tag
)
kyoto.columns = ["place", "code", "year", "bloom_day", "average_30yr"]
kyoto = kyoto.dropna(subset=["bloom_day"]).astype({"bloom_day": int})
save(kyoto[["year", "bloom_day"]], "kyoto_blossoms")

# --- The Datasaurus Dozen: 13 datasets with the same averages ----------------
save(pd.read_csv(
    "https://raw.githubusercontent.com/jumpingrivers/datasauRus/main/inst/extdata/DatasaurusDozen-Long.tsv",
    sep="\t",
), "datasaurus")

# --- Python plotting libraries: a popularity snapshot ------------------------
# Typed in by hand on 2026-12-23 from:
#   GitHub stars ......... api.github.com/repos/<owner>/<repo>
#   Downloads last month . pypistats.org/api/packages/<name>/recent
save(pd.DataFrame({
    "library": ["matplotlib", "plotly", "altair", "seaborn", "bokeh", "plotnine"],
    "downloads_last_month": [208449631, 62552895, 42573494, 30996625, 5716062, 1469359],
    "github_stars": [23616, 18996, 10542, 14160, 20511, 4793],
    "as_of": "2026-12-23",
}), "python_viz_libraries")

# --- Frond of You: a made-up plant shop's 2025 sales -------------------------
# Synthetic on purpose. One row is one LINE on a receipt, not one plant and not one
# order, which sets a trap: counting rows is not the same as adding up sales.
rng = np.random.default_rng(7)
plants = {
    # plant: (price, popularity, typical units per line, chance of selling online, average rating)
    "Succulent": (6, 20, 3.2, 0.35, 4.6),
    "Pothos": (14, 17, 1.5, 0.45, 4.7),
    "Snake Plant": (24, 13, 1.2, 0.50, 4.8),
    "Spider Plant": (12, 11, 1.4, 0.40, 4.5),
    "Peace Lily": (22, 9, 1.1, 0.45, 4.2),
    "Boston Fern": (18, 8, 1.2, 0.25, 3.6),
    "Monstera": (48, 9, 1.1, 0.60, 4.4),
    "Orchid": (35, 6, 1.1, 0.30, 3.9),
    "Fiddle Leaf Fig": (85, 5, 1.0, 0.35, 3.1),
    "Venus Flytrap": (11, 2, 1.3, 0.70, 4.0),
}
season = {1: 0.8, 2: 0.95, 3: 1.2, 4: 1.45, 5: 1.6, 6: 1.15, 7: 0.9, 8: 0.85, 9: 1.0, 10: 0.95, 11: 1.0, 12: 1.3}
names = list(plants)
weights = np.array([plants[p][1] for p in names], dtype=float)
rows, order_id = [], 1000
for day in pd.date_range("2025-01-01", "2025-12-31"):
    weekend = 1.8 if day.day_of_week >= 5 else 1.0
    for _ in range(rng.poisson(9 * season[day.month] * weekend)):
        order_id += 1
        online = rng.random() < 0.42
        # The store opens at 9 and closes at 7. The website never sleeps, but it does get busy at night.
        hour = int(np.clip(rng.normal(20, 2.2), 6, 23)) if online else int(np.clip(rng.normal(13.5, 2.4), 9, 18))
        region = rng.choice(["Local", "Regional", "Cross-country"], p=[0.4, 0.35, 0.25]) if online else None
        # In-store buyers carry the plant home, so their delivery takes 0 days.
        days = int(1 + rng.gamma(2.2, {"Local": 0.5, "Regional": 1.1, "Cross-country": 1.9}[region])) if online else 0
        # Shoppers choose plants to match the channel: some ship well, some really don't.
        fit = np.array([plants[p][3] if online else 1 - plants[p][3] for p in names])
        boost = np.array([2.5 if (p == "Orchid" and day.month in (2, 5)) else 1.0 for p in names])
        chance = weights * fit * boost
        for plant in rng.choice(names, size=rng.choice([1, 2, 3], p=[0.62, 0.27, 0.11]), replace=False,
                                p=chance / chance.sum()):
            price, _, typical, _, stars = plants[plant]
            units = 1 + rng.poisson(typical - 1)
            rated = rng.random() < 0.35
            rows.append({
                "order_id": order_id,
                "date": day,
                "hour": hour,
                "channel": "Online" if online else "In store",
                "region": region,
                "plant": plant,
                "units": units,
                "unit_price": price,
                "sales": units * price,
                "delivery_days": days,
                "rating": int(np.clip(round(rng.normal(stars, 0.8)), 1, 5)) if rated else None,
            })
shop = pd.DataFrame(rows)
shop["rating"] = shop["rating"].astype("Int64")
save(shop, "plant_shop")
