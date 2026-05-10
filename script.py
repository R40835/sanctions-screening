import pandas as pd
from utils import standardise_name, deduplicate_list, country_birth, entity_types

path = "UK-Sanctions-List.csv"

df_raw = pd.read_csv(
    path,
    engine="python",
    skiprows=1
)

df = df_raw.copy()

# dropping duplicate rows
df = df.drop_duplicates()

# dealing with inconsistencies
# gender
df["Gender"] = df["Gender"].str.lower()

# names
df["Name 1"] = standardise_name(df["Name 1"]) 
df["Name 6"] = standardise_name(df["Name 6"]) 
df["Name 2"] = standardise_name(df["Name 2"]) 
df["Name 3"] = standardise_name(df["Name 3"]) 
df["Name 4"] = standardise_name(df["Name 4"]) 
df["Name 5"] = standardise_name(df["Name 5"]) 

# creating a full name columns
name_cols = [
    "Name 1",
    "Name 2",
    "Name 3",
    "Name 4",
    "Name 5",
    "Name 6"
]

df["Full Name"] = (
    df[name_cols]
    .fillna("")
    .agg(" ".join, axis=1)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

# Name Type inconsistency
df["Name type"] = (
    df["Name type"]
    .str.strip()
    .replace({
        "ALias": "Alias",
        "Primary name": "Primary Name",
        "Primary name variation": "Primary Name Variation"
    })
)

# adding missing dots
df["Other Information"] = (
    df["Other Information"]
    .str.replace(r"([A-Za-z]{2}[ei])(\d{3})", r"\1.\2", regex=True)
)

# adding related individuals/entities UN reference numbers
Individual_pattern = r"\b[A-Za-z]{2}[i]\.?\d{3}\b"
entity_pattern = r"\b[A-Za-z]{2}[e]\.?\d{3}\b"

df["Associated Individual UN Reference Numbers"] = (
    df["Other Information"]
    .str.findall(f"({Individual_pattern})")
    .apply(deduplicate_list)
    .str.join(", ")
)

df["Associated Entity UN Reference Numbers"] = (
    df["Other Information"]
    .str.findall(f"({entity_pattern})")
    .apply(deduplicate_list)
    .str.join(", ")
)

# adding full address column
address_cols = [
    "Address Line 1", "Address Line 2", "Address Line 3",
    "Address Line 4", "Address Line 5", "Address Line 6",
    "Address Postal Code"
]

df["Full Address"] = (
    df[address_cols]
    .fillna("")
    .agg(", ".join, axis=1)
    .str.replace(r"\s+", " ", regex=True)
    .str.replace(r"(, )+", ", ", regex=True)
    .str.strip(", ")
)

# address country
df["Address Country"] = df["Address Country"].replace("DPRK", "North Korea")
df["Address Country"].value_counts().loc[["North Korea"]]

# country of nationality
df["Nationality(/ies)"] = df["Nationality(/ies)"].replace("DPRK", "North Korea")

# country of birth
df["Country of birth"] = (
    df["Country of birth"]
    .str.strip()
    .replace(country_birth)
)

# date of birth
df["D.O.B"] = df["D.O.B"].replace("'00/00/1975", "01/01/1975")
df.loc[df["D.O.B"].str.len() == 4, "D.O.B"] = (
    "mm/dd/" + df.loc[df["D.O.B"].str.len() == 4, "D.O.B"]
)

# cleaning passport numbers
df["Passport number"] = (
    df["Passport number"]
    .str.strip()
    .str.lstrip("'")
    .str.replace(r"\s+", " ", regex=True)
)

# cleaning national identifier number
df["National Identifier number"] = (
    df["National Identifier number"]
    .str.strip()
    .str.lstrip("'")
    .str.replace(r"\s+", " ", regex=True)
)

# normalising type of entity
df["Type of entity"] = (
    df["Type of entity"]
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)
    .str.lower()
)

df["Type of entity"] = df["Type of entity"].replace(entity_types)

# cleaning phone numbers
df["Phone number"] = (
    df["Phone number"]
    .str.strip()
    .str.lstrip("'")
    .str.replace(r"\s+", " ", regex=True)
    .str.replace(r"\+\s+", "+", regex=True)
)

# cleaning registration numbers
df["Business registration number (s)"] = (
    df["Business registration number (s)"]
    .str.strip()
    .str.lstrip("'")
    .str.replace(r"\s+", " ", regex=True)
)

# formatting IMO numbers for ships
df.loc[
    df["IMO number"].str.len() == 10,
    "IMO number"
] = (
    df.loc[
        df["IMO number"].str.len() == 10,
        "IMO number"
    ].str[3:]
)

# renaming some columns
df = df.rename(columns={"D.O.B": "Date of Birth"})
df = df.rename(columns={"Address Country": "Country of Address"})
df = df.rename(columns={"Nationality(/ies)": "Country of Nationality"})
df = df.rename(columns={"Country of birth": "Country of Birth"})
df = df.rename(columns={"Country of birth": "Country of Birth"})

# only keeping information needed to map customer records
cols = [
    # IDs
    "Unique ID",
    "UN Reference Number",

    "Designation Type",

    # Names
    "Name 6",
    "Name 1",
    "Name 2",
    "Name 3",
    "Name 4",
    "Name 5",
    "Full Name",
    "Name type",
    "Alias strength",

    # other individual info
    "Date of Birth",
    "Gender",

    # Indentifiers
    "National Identifier number",
    "Passport number",

    # associated countries
    "Country of Address",
    "Country of Nationality",
    "Country of Birth",

    # associated UN codes 
    "Associated Individual UN Reference Numbers",
    "Associated Entity UN Reference Numbers",

    # address
    "Address Line 1",
    "Address Line 2",
    "Address Line 3",
    "Address Line 4",
    "Address Line 5",
    "Address Line 6",
    "Address Postal Code",
    "Full Address",

    # Entity
    "Type of entity",
    "Business registration number (s)",
    "Website", 
    "Email address",
    "Phone number",
    "Parent company",
    "Subsidiaries",

    # Ship
    "Type of ship",
    "IMO number",
    "Current owner/operator (s)",
    "Previous owner/operator (s)",
    "Current believed flag of ship",
    "Previous flags",
    "Year Built",
    "Tonnage of ship",
    "Length of ship",
]

# creating a CSV file for screening
df[cols].to_csv(
    "screening_dataset.csv",
    index=False
)