from flask import Flask, render_template, request, jsonify
import heapq

app = Flask(__name__)

# Graph class to handle MST operations
class Graph:
    def __init__(self, vertices):
        self.V = vertices  # Number of vertices
        self.graph = {i: [] for i in range(vertices)}  # Adjacency list

    def add_edge(self, u, v, weight):
        # Add edge to both directions since it's an undirected graph
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight))

    def prims_mst(self):
        # Implementation of Prim's Algorithm using a Min-Heap (Priority Queue)
        # Time Complexity: O(E log V)
        
        # Priority queue to store (weight, vertex, parent)
        # Start with vertex 0. Weight 0, no parent (-1)
        pq = [(0, 0, -1)]
        
        visited = set()
        mst_cost = 0
        mst_edges = []
        
        while pq:
            # Pop the edge with the smallest weight
            weight, u, parent = heapq.heappop(pq)
            
            # If vertex u is already visited, skip it
            if u in visited:
                continue
            
            # Mark vertex u as visited
            visited.add(u)
            mst_cost += weight
            
            # If valid parent, add edge to MST result
            if parent != -1:
                mst_edges.append({
                    "u": parent,
                    "v": u,
                    "weight": weight
                })
            
            # Push adjacent vertices to the priority queue
            for v, w in self.graph[u]:
                if v not in visited:
                    heapq.heappush(pq, (w, v, u))
                    
        return mst_edges, mst_cost

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/compute-mst', methods=['POST'])
def compute_mst():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "Invalid data provided"}), 400
            
        num_cities = int(data.get('num_cities', 0))
        roads = data.get('roads', [])
        
        if num_cities <= 0:
            return jsonify({"error": "Number of cities must be greater than 0"}), 400
            
        g = Graph(num_cities)
        
        for road in roads:
            # road is expected to be [u, v, weight]
            # Ensure valid indices and weight
            u, v, w = int(road['u']), int(road['v']), int(road['w'])
            if 0 <= u < num_cities and 0 <= v < num_cities and w >= 0:
                g.add_edge(u, v, w)
            else:
                 return jsonify({"error": f"Invalid road data: {u}-{v} with weight {w}"}), 400

        mst_edges, total_cost = g.prims_mst()
        
        # Check if all nodes are visited (optional: check if Graph is connected)
        
        return jsonify({
            "mst_edges": mst_edges,
            "total_cost": total_cost,
            "message": "Minimum Spanning Tree computed successfully."
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
