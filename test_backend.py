import unittest
import json
from app import app

class TestBackend(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_compute_mst(self):
        url = "/compute-mst"
        
        # Test Case 1: Standard case
        payload = {
            "num_cities": 4,
            "roads": [
                {"u": 0, "v": 1, "w": 10},
                {"u": 0, "v": 2, "w": 6},
                {"u": 0, "v": 3, "w": 5},
                {"u": 1, "v": 3, "w": 15},
                {"u": 2, "v": 3, "w": 4}
            ]
        }
        
        response = self.client.post(url, json=payload)
        self.assertEqual(response.status_code, 200)
        
        data = response.get_json()
        print(f"\nTotal Cost: {data['total_cost']}")
        print(f"MST Edges: {data['mst_edges']}")
        
        # Expected cost is 19
        self.assertEqual(data['total_cost'], 19)
        print("Cost Matches Expected (19).")

if __name__ == "__main__":
    unittest.main()
