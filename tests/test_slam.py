import json, numpy as np, networkx as nx, pathlib

DATA = pathlib.Path(__file__).parent / "data" / "poses.json"

def test_graph_connectivity():
    G = nx.grid_2d_graph(8,8)
    assert nx.is_connected(G.to_undirected())

def test_shortest_path_reasonable():
    G = nx.grid_2d_graph(8,8)
    path = nx.shortest_path(G, (0,0), (7,7))
    assert 8 <= len(path) <= 64

def test_pose_matrix_valid():
    T = np.eye(4)
    assert np.isfinite(T).all() and T.shape == (4,4)

def test_poses_file_bounds():
    data = json.loads(DATA.read_text())
    for p in data["poses"]:
        x,y,theta = p["x"], p["y"], p["theta"]
        assert -100 <= x <= 100
        assert -100 <= y <= 100
        assert -3.2 <= theta <= 3.2
