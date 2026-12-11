# graph_data.py
# Local-verified undirected graph of Biri, Northern Samar
# Models the real branches starting from Biri Poblacion Port, barangay roads,
# rock formation trails, and coastal walkbridges to Tampipi and Cawayan.

BIRI_GRAPH = {
    # --- Central Hub: Biri Poblacion Port & Its 5 Main Branches ---
    "Biri Poblacion Port": [
        "Poblacion Public Cemetery",
        "Biri Municipal Hall",
        "Biri Fish Landing (Market)",
        "Biri Municipal Covered Court",
        "Talisay (Brgy. Progress)",
    ],

    # Branch 1: Northbound Cemetery -> Matangyaron Corridor
    "Poblacion Public Cemetery": [
        "Biri Poblacion Port",
        "Matangyaron",
    ],
    "Matangyaron": [
        "Poblacion Public Cemetery",
    ],

    # Branch 2: Municipal Hall -> Villa Amor -> Bareis -> Palhugan (Brgy. Sto. Nino) -> Palhugan Port
    "Biri Municipal Hall": [
        "Biri Poblacion Port",
        "Villa Amor",
    ],
    "Villa Amor": [
        "Biri Municipal Hall",
        "Bareis",
    ],
    "Bareis": [
        "Villa Amor",
        "Palhugan (Brgy. Sto. Nino)",
    ],
    "Palhugan (Brgy. Sto. Nino)": [
        "Bareis",
        "Palhugan Port",
    ],
    "Palhugan Port": [
        "Palhugan (Brgy. Sto. Nino)",
    ],

    # Branch 3: Biri Fish Landing (Market)
    "Biri Fish Landing (Market)": [
        "Biri Poblacion Port",
    ],

    # Branch 4: Biri Municipal Covered Court -> St. Vincent Ferrer Parish
    "Biri Municipal Covered Court": [
        "Biri Poblacion Port",
        "St. Vincent Ferrer Parish",
    ],
    "St. Vincent Ferrer Parish": [
        "Biri Municipal Covered Court",
    ],

    # Branch 5: Talisay (Brgy. Progress) -> Magasang Trails & Bel-at / Basud Corridor
    "Talisay (Brgy. Progress)": [
        "Biri Poblacion Port",
        "Magasang Trail 1 (Bulod Area)",
        "Magasang Trail 2 (Brgy. Progress)",
        "Princess LJ Hotel & Restaurant",
    ],

    # Magasang Dual-Trail Route
    "Magasang Trail 1 (Bulod Area)": [
        "Magasang Beach",
        "Talisay (Brgy. Progress)",
    ],
    "Magasang Trail 2 (Brgy. Progress)": [
        "Talisay (Brgy. Progress)",
        "Magasang Beach",
    ],
    "Magasang Beach": [
        "Magasang Trail 1 (Bulod Area)",
        "Magasang Trail 2 (Brgy. Progress)",
        "Magasang Rock Formations",
    ],
    "Magasang Rock Formations": [
        "Magasang Beach",
    ],

    # Bel-at & Basud Walkbridges Corridor
    "Princess LJ Hotel & Restaurant": [
        "Talisay (Brgy. Progress)",
        "Ahmara's Inn",
    ],
    "Ahmara's Inn": [
        "Princess LJ Hotel & Restaurant",
        "Bel-at Boardwalk",
        "Basud",
    ],
    "Bel-at Boardwalk": [
        "Ahmara's Inn",
        "Bel-at Rock Formations",
    ],
    "Bel-at Rock Formations": [
        "Bel-at Boardwalk",
    ],

    # Basud & Walkbridges to Tampipi and Cawayan
    "Basud": [
        "Ahmara's Inn",
        "Walkbridge (Basud to Tampipi)",
        "Walkbridge (Basud to Cawayan)",
    ],
    "Walkbridge (Basud to Tampipi)": [
        "Basud",
        "Tampipi",
    ],
    "Tampipi": [
        "Walkbridge (Basud to Tampipi)",
    ],
    "Walkbridge (Basud to Cawayan)": [
        "Basud",
        "Cawayan",
    ],
    "Cawayan": [
        "Walkbridge (Basud to Cawayan)",
    ],
}
