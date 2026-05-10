import pandas as pd


def standardise_name(col: pd.Series) -> None:
    """
    writes names in lowercase, strip whitespaces, removes punctuation, and collapse extra whitespaces
    """
    return (
        col
        .str.lower()
        .str.replace(r"[^\w\s]", " ", regex=True)
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )


def deduplicate_list(x: list) -> list:
    """
    deduplicate a list while preserving its order
    """
    if isinstance(x, list):
        return list(dict.fromkeys(x))
    return []


# for some specific country inconsistencies
country_birth = {
    "DPRK": "North Korea",

    "Former USSR Currently Ukraine": "Ukraine",
    "Former USSR, now Ukraine": "Ukraine",
    "Ukrainian SSR (now Ukraine)": "Ukraine",
    "Ukrainian SSR": "Ukraine",

    "Former USSR Currently Belarus": "Belarus",
    "Former USSR, currently Belarus": "Belarus",
    "former USSR (now Belarus)": "Belarus",
    "Former USSR (now Belarus)": "Belarus",
    "Former USSR Now Belarus": "Belarus",
    "Belarusian SSR, (now Belarus)": "Belarus",

    "Russia (USSR)": "Russia",
    "USSR (now Russian Federation)": "Russia",
    "Russian SFSR, (now Russian Federation)": "Russia",
    "Russian Soviet Federative Socialist Republic (RSFSR)": "Russia",
    "Russian Federation": "Russia",
    "Komi ASSR (now Russian Federation)": "Russia",
    "Yakut Autonomous SSR": "Russia",
    "Yakut Autonomous SSR (now Russian Federation)": "Russia",

    "former USSR Currently Russia" : "Russia",

    "Former German Democratic Republic": "Germany",

    "Moldovian SSR (now Republic of Moldovia)": "Moldova",
    "Moldovan SSR (now Republic of Moldova)": "Moldova",
    "USSR (now Moldova)": "Moldova",

    "Kazakh SSR": "Kazakhstan",
    "Kazakh Soviet Socialist Republic": "Kazakhstan",
    "Kazakh Soviet Socialist Republic (now Kazakhstan)": "Kazakhstan",

    "Kyrgyz SSR (now Kyrgyzstan)": "Kyrgyzstan",
    "Former USSR, now Kyrgyzstan": "Kyrgyzstan",

    "Uzbekistan SSR (now Uzbekistan)": "Uzbekistan",
    "Former USSR, now Azerbaijan": "Azerbaijan",
}

# for some entity type specific inconsistencies
entity_types = {
    "pjsc": "public joint stock company",
    "jsc": "joint stock company",
    "llc": "limited liability company",
    "joint-stock company": "joint stock company",
    "open joint stock company (ojsc)": "open joint stock company (ojsc)",
    "public joint-stock company": "public joint stock company",
    "public joint-stock": "public joint stock company",
}