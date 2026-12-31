# Exercise 6 – Merge different datasets
# Run after cdc_clean and cms_clean have been created.

from pathlib import Path
import pandas as pd

out_dir = Path("exercises/06-merge-datasets")
out_dir.mkdir(parents=True, exist_ok=True)

cdc_geo = cdc_clean[["stateabbr", "locationname"]].drop_duplicates().copy()
cms_geo = cms_clean[["State", "County/Parish"]].dropna(
    subset=["State", "County/Parish"]
).copy()

cdc_geo["state"] = cdc_geo["stateabbr"].astype(str).str.strip().str.upper()
cdc_geo["county"] = cdc_geo["locationname"].astype(str).str.strip().str.upper()

cms_geo["state"] = cms_geo["State"].astype(str).str.strip().str.upper()
cms_geo["county"] = cms_geo["County/Parish"].astype(str).str.strip().str.upper()

cms_counts = (
    cms_geo.groupby(["state", "county"])
    .size()
    .reset_index(name="cms_records")
)

merged = cdc_geo.merge(
    cms_counts,
    on=["state", "county"],
    how="left",
    validate="one_to_one"
)

matched = merged["cms_records"].notna()
merged["match_status"] = matched.map({True: "Matched", False: "No exact match"})
merged["cms_records"] = merged["cms_records"].fillna(0).astype(int)

summary = pd.DataFrame({
    "measure": [
        "CDC county/state combinations",
        "CMS county/state combinations",
        "Exact matches",
        "CDC combinations without an exact match",
        "Rows in merged dataset"
    ],
    "value": [
        len(cdc_geo),
        len(cms_counts),
        int(matched.sum()),
        int((~matched).sum()),
        len(merged)
    ]
})

merged.to_csv(out_dir / "exercise6_county_merge.csv", index=False)
summary.to_csv(out_dir / "exercise6_merge_summary.csv", index=False)

print(summary.to_string(index=False))
print("\nCMS records per matched county:")
print(merged.loc[matched, "cms_records"].describe())
