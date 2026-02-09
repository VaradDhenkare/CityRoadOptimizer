document.addEventListener('DOMContentLoaded', () => {
    const optimizeBtn = document.getElementById('optimizeBtn');
    const resultSection = document.getElementById('resultSection');
    const totalCostDisplay = document.getElementById('totalCost');
    const mstEdgesList = document.getElementById('mstEdgesList');

    optimizeBtn.addEventListener('click', async () => {
        const numCitiesInput = document.getElementById('numCities').value;
        const roadInput = document.getElementById('roadInput').value;

        // Basic Validation
        if (!numCitiesInput || !roadInput) {
            alert("Please fill in all fields.");
            return;
        }

        const numCities = parseInt(numCitiesInput);
        const roads = [];
        const lines = roadInput.trim().split('\n');

        for (let line of lines) {
            const parts = line.trim().split(/\s+/);
            if (parts.length === 3) {
                roads.push({
                    u: parseInt(parts[0]),
                    v: parseInt(parts[1]),
                    w: parseInt(parts[2])
                });
            }
        }

        if (roads.length === 0) {
            alert("Please enter valid road data.");
            return;
        }

        // Prepare data for backend
        const payload = {
            num_cities: numCities,
            roads: roads
        };

        try {
            const response = await fetch('/compute-mst', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || "Unknown error occurred");
            }

            const data = await response.json();
            displayResults(data);

        } catch (error) {
            console.error('Error:', error);
            alert(`Error processing request: ${error.message}`);
        }
    });

    function displayResults(data) {
        resultSection.style.display = 'block';
        totalCostDisplay.textContent = data.total_cost;
        mstEdgesList.innerHTML = '';

        if (data.mst_edges.length === 0) {
            mstEdgesList.innerHTML = '<li>No edges selected (Single node or disconnected graph)</li>';
            return;
        }

        data.mst_edges.forEach(edge => {
            const li = document.createElement('li');
            li.innerHTML = `<span>City ${edge.u} &harr; City ${edge.v}</span> <span>Dist: ${edge.weight}</span>`;
            mstEdgesList.appendChild(li);
        });
    }
});
