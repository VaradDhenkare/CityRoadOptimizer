# City Road Network Optimizer

## Overview
This project is a full-stack web application designed to optimize city road networks by calculating the Minimum Spanning Tree (MST). It allows users to input cities and road distances and visualizes the most cost-effective way to connect all cities using **Prim's Algorithm**.

## Tech Stack
- **Backend:** Python (Flask)
- **Frontend:** HTML, CSS, JavaScript (Vanilla)
- **Algorithm:** Prim's Algorithm (Greedy Approach)

## Features
- **User Interface:** Clean and simple UI to enter the number of cities and road details.
- **Optimization:** Computes the MST to minimize the total road construction cost.
- **Visualization:** Displays the selected roads and the total minimum cost.

## Setup Instructions

### Prerequisites
- Python 3.x installed

### Running the Application

1. **Clone or Download the Project**
   Ensure you have the project files in the following structure:
   ```
   /CityRoadNetwork
   ├── app.py
   ├── README.md
   ├── static
   │   ├── style.css
   │   └── script.js
   └── templates
       └── index.html
   ```

2. **Run the Backend**
   Open a terminal in the project directory and run:
   ```bash
   python app.py
   ```
   *Note: If you don't have Flask installed, run `pip install flask` first.*

3. **Access the Application**
   Open your web browser and go to: `http://127.0.0.1:5000`

## Usage
1. Enter the **Number of Cities** (e.g., `4`).
2. Enter the **Roads** in the format: `City1 City2 Distance`.
   - Example:
     ```
     0 1 10
     0 2 6
     0 3 5
     1 3 15
     2 3 4
     ```
3. Click **"Optimize Road Network"**.
4. View the **Total Minimum Cost** and the list of **Selected Roads**.

## Algorithm Details

### Why Prim's Algorithm?
We chose Prim's Algorithm over others for this specific use case:
- **vs. Kruskal's:** Prim's is generally faster for dense graphs (lots of roads between cities) when implemented with a binary heap or Fibonacci heap. It grows the MST from a starting vertex, which feels natural for network expansion.
- **vs. Dijkstra's:** Dijkstra's is for Shortest Paths (point A to point B), whereas Prim's is for Minimum Spanning Trees (connecting ALL points with minimum total weight).

### Time Complexity
- **Time:** `O(E log V)` where E is the number of edges (roads) and V is the number of vertices (cities). This is achieved using a Min-Heap (Priority Queue).
- **Space:** `O(V + E)` to store the graph and priority queue.

## Real-World Applications
- **Road Networks:** Designing the cheapest way to connect multiple cities.
- **Telecommunications:** Laying cables to connect servers/homes with minimal wire length.
- **Power Grids:** Connecting power stations to substations with minimal infrastructure cost.
- **Pipelines:** Optimizing water or gas pipeline routes.
