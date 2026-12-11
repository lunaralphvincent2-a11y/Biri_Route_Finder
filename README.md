# Municipality Route Finder: Biri, Northern Samar

## Overview
A Python console application that models the real local road network, barangay routes, rock formation trails, and coastal walkbridges of **Biri, Northern Samar** as an unweighted, undirected graph. Users can select a starting location, a destination, and choose between **Breadth-First Search (BFS)** and **Depth-First Search (DFS)** to find a valid route.

## Graph Model & Assumptions
- **Nodes (25 total):**
  - **Central Hub:** `Biri Poblacion Port`
  - **Branch 1 (Cemetery / Matangyaron):** `Poblacion Public Cemetery`, `Matangyaron`
  - **Branch 2 (Western / Sto. Niño Corridor):** `Biri Municipal Hall`, `Villa Amor`, `Bareis`, `Palhugan (Brgy. Sto. Nino)`, `Palhugan Port`
  - **Branch 3 (Waterfront Market):** `Biri Fish Landing (Market)`
  - **Branch 4 (Civic / Parish):** `Biri Municipal Covered Court`, `St. Vincent Ferrer Parish`
  - **Branch 5 (Talisay / Magasang / Bel-at / Basud):** `Talisay (Brgy. Progress)`, `Magasang Trail 1 (Bulod Area)`, `Magasang Trail 2 (Brgy. Progress)`, `Magasang Beach`, `Magasang Rock Formations`, `Princess LJ Hotel & Restaurant`, `Ahmara's Inn`, `Bel-at Boardwalk`, `Bel-at Rock Formations`, `Basud`, `Walkbridge (Basud to Tampipi)`, `Tampipi`, `Walkbridge (Basud to Cawayan)`, `Cawayan`
- **Edges (25 bidirectional connections):** Municipal roads, barangay pathways, rock formation trails, and pedestrian walkbridges.
- **Assumptions:**
  1. **Unweighted Edges:** Every road, trail, or walkbridge segment counts as 1 edge regardless of physical distance.
  2. **Connected Land & Walkbridge Network:** All 25 modeled locations are interconnected via municipal roads, trails, or pedestrian walkbridges (`Walkbridge (Basud to Tampipi)` and `Walkbridge (Basud to Cawayan)`).

---

## Visual Connection Graph

### 1. Interactive Network Diagram (Mermaid)
```mermaid
graph TD
    PORT["Biri Poblacion Port"]

    %% Branch 1: Cemetery -> Matangyaron
    PORT --- CEM["Poblacion Public Cemetery"]
    CEM --- MAT["Matangyaron"]

    %% Branch 2: Municipal Hall -> Palhugan Port
    PORT --- HALL["Biri Municipal Hall"]
    HALL --- VILLA["Villa Amor"]
    VILLA --- BAREIS["Bareis"]
    BAREIS --- PAL["Palhugan (Brgy. Sto. Nino)"]
    PAL --- PALPORT["Palhugan Port"]

    %% Branch 3: Fish Landing
    PORT --- FISH["Biri Fish Landing (Market)"]

    %% Branch 4: Covered Court -> Parish
    PORT --- COURT["Biri Municipal Covered Court"]
    COURT --- PARISH["St. Vincent Ferrer Parish"]

    %% Branch 5: Talisay (Brgy. Progress)
    PORT --- TAL["Talisay (Brgy. Progress)"]

    %% Magasang Dual Trails
    TAL --- MT1["Magasang Trail 1 (Bulod Area)"]
    TAL --- MT2["Magasang Trail 2 (Brgy. Progress)"]
    MT1 --- MBEACH["Magasang Beach"]
    MT2 --- MBEACH
    MBEACH --- MRF["Magasang Rock Formations"]

    %% Bel-at & Basud Walkbridges
    TAL --- PLJ["Princess LJ Hotel & Restaurant"]
    PLJ --- AHMARA["Ahmara's Inn"]
    AHMARA --- BBW["Bel-at Boardwalk"]
    BBW --- BRF["Bel-at Rock Formations"]

    AHMARA --- BASUD["Basud"]
    BASUD --- WBT["Walkbridge (Basud to Tampipi)"]
    WBT --- TAMPIPI["Tampipi"]
    BASUD --- WBC["Walkbridge (Basud to Cawayan)"]
    WBC --- CAWAYAN["Cawayan"]
```

### 2. ASCII Topology Map (Plain-Text View)
```text
                                                               [Matangyaron]
                                                                      |
                                                         [Poblacion Public Cemetery]
                                                                      |
 [Palhugan Port]--[Palhugan(Sto. Nino)]--[Bareis]--[Villa Amor]--[Biri Municipal Hall]
                                                                       |
 [St. Vincent Ferrer Parish]--[Biri Municipal Covered Court]--[Biri Poblacion Port]--[Biri Fish Landing (Market)]
                                                                       |
                                                           [Talisay (Brgy. Progress)]
                                                            /          |
                 [Magasang Trail 1 (Bulod)]   [Magasang Trail 2]   [Princess LJ Hotel & Restaurant]
                               \                 /                                     |                                                                                                           [Magasang Beach]                                    [Ahmara's Inn]                                                                 
                                        |                                                 /   \                                                                                                      [Magasang Rock Formations]              [Bel-at Boardwalk]   [Basud]
                                                                                        |          |                                                                                                                                   [Bel-at Rock Formations]       |
                                                                                                   |
                                                                                                /     \                          
                                                                                       [Walkbridge   [Walkbridge
                                                                                       to Tampipi]   to Cawayan]
                                                                                            |             |
                                                                                       [Tampipi]     [Cawayan]
```

---

## How to Run
1. Ensure Python 3.8+ is installed.
2. Clone or extract the repository:
   ```bash
   git clone <your-repo-url>
   cd biri-route-finder
   ```
3. Run the console application:
   ```bash
   python main.py
   ```
4. Run the automated unit tests:
   ```bash
   python -m unittest discover tests
   ```

## Algorithms Implemented
- **Breadth-First Search (BFS):** Uses a FIFO queue (`collections.deque`) and a `visited` set to expand routes level by level. Guarantees the route with the **fewest segments**.
- **Depth-First Search (DFS):** Uses a LIFO stack and a `visited` set to explore deep along one branch before backtracking. Finds a valid route if one exists, though not necessarily the shortest.

## Testing & Verification
1. **Valid Route Testing (BFS & DFS):** Verified routes across all 5 branches from `Biri Poblacion Port`, including the dual-trail loop between `Magasang Trail 1 (Bulod Area)` and `Magasang Trail 2 (Brgy. Progress)`.
2. **Invalid Location Handling:** Tested entering unknown location names and out-of-range numbers (e.g., `0`, `999`, `"Unknown Place"`), confirming the CLI displays `[Error] Unknown location entered. Please select from the listed locations.`
3. **Disconnected Graph ("No Route Exists") Testing:** Tested `bfs_shortest_path()` and `dfs_path()` against an isolated test node with an empty neighbor list (`[]`) in `tests/test_routes.py`, verifying both functions return `None` and `main.py` prints `No route exists between '<start>' and '<destination>'.`

## Sample Program Outputs

### 1. Successful Route to Cawayan via Walkbridge (BFS)
```text
Starting point: Biri Poblacion Port
Destination: Cawayan
Choose an algorithm:
  1. BFS
  2. DFS
> 1

Route found using BFS (6 segment(s)):
Biri Poblacion Port -> Talisay (Brgy. Progress) -> Princess LJ Hotel & Restaurant -> Ahmara's Inn -> Basud -> Walkbridge (Basud to Cawayan) -> Cawayan
```

### 2. Dual-Trail Route: Magasang Trail 1 to Magasang Trail 2 (BFS & DFS)
```text
Starting point: Magasang Trail 1 (Bulod Area)
Destination: Magasang Trail 2 (Brgy. Progress)

> BFS (2 segment(s)):
Magasang Trail 1 (Bulod Area) -> Magasang Beach -> Magasang Trail 2 (Brgy. Progress)

> DFS (2 segment(s)):
Magasang Trail 1 (Bulod Area) -> Magasang Beach -> Magasang Trail 2 (Brgy. Progress)
```

### 3. Successful Route to Palhugan Port (BFS)
```text
Starting point: Biri Poblacion Port
Destination: Palhugan Port
Choose an algorithm:
  1. BFS
  2. DFS
> 1

Route found using BFS (5 segment(s)):
Biri Poblacion Port -> Biri Municipal Hall -> Villa Amor -> Bareis -> Palhugan (Brgy. Sto. Nino) -> Palhugan Port
```

### 4. Unknown Location Handling
```text
Starting point: Biri Poblacion Port
Destination: Unknown Location

[Error] Unknown location entered. Please select from the listed locations.
```

## Team Contributions
See [Contributions.md](Contributions.md) for the complete contribution log, meeting notes, and team documentation photo.

| Member | Role | Contributions | Files |
| :--- | :--- | :--- | :--- |
| Member 1 (Angel D. Rom) | Graph and map design | Researched Biri, chose the locations and connections, wrote the assumptions, drew the map diagram | `graph_data.py`, `README.md` |
| Member 2 (Ralph Vincent B. Luna) | Algorithm implementation | Wrote BFS, DFS, and path reconstruction | `algorithms.py`, `README.md` |
| Member 3 (Dave M. Aponte) | User input and output | Built the console interface and input validation | `main.py`, `README.md` |
| Member 4 (Christopher Espinola) | Testing and documentation | Wrote the automated tests, ran the manual tests, finished the README | `tests/test_routes.py`, `README.md`, `Contributions.md`, `docs/team_documentation.jpg` |
