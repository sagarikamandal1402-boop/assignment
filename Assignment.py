import streamlit as st
import pandas as pd
import networkx as nx
import plotly.graph_objects as go

st.set_page_config(
    page_title="Criminal Network Analysis",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 AI-Powered Criminal Network Analysis System")

st.write(
    "Analyze entities, relationships and suspicious activity "
    "using graph-based intelligence."
)

# -----------------------------
# Sample Data
# -----------------------------

data = {
    "Person": [
        "Rahul",
        "Rahul",
        "Amit",
        "Amit",
        "Sameer",
        "Sameer",
        "Priya"
    ],

    "Connected_To": [
        "Amit",
        "Sameer",
        "Sameer",
        "Priya",
        "Priya",
        "Rahul",
        "Rahul"
    ],

    "Location": [
        "Mumbai",
        "Pune",
        "Mumbai",
        "Delhi",
        "Pune",
        "Mumbai",
        "Delhi"
    ]
}

df = pd.DataFrame(data)

# -----------------------------
# Metrics
# -----------------------------

people = set(df["Person"])
connections = len(df)
locations = df["Location"].nunique()

G = nx.Graph()

for _, row in df.iterrows():
    G.add_edge(
        row["Person"],
        row["Connected_To"]
    )

centrality = nx.degree_centrality(G)

alerts = sum(
    1 for value in centrality.values()
    if value > 0.6
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Persons", len(people))
col2.metric("Connections", connections)
col3.metric("Locations", locations)
col4.metric("High Connectivity", alerts)

st.divider()

# -----------------------------
# Network Graph
# -----------------------------

st.subheader("🕸️ Criminal Network")

pos = nx.spring_layout(G, seed=42)

edge_x = []
edge_y = []

for edge in G.edges():

    x0, y0 = pos[edge[0]]
    x1, y1 = pos[edge[1]]

    edge_x.extend([x0, x1, None])
    edge_y.extend([y0, y1, None])

edge_trace = go.Scatter(
    x=edge_x,
    y=edge_y,
    mode="lines",
    hoverinfo="none"
)

node_x = []
node_y = []
node_text = []

for node in G.nodes():

    x, y = pos[node]

    node_x.append(x)
    node_y.append(y)

    score = centrality[node]

    node_text.append(
        f"{node}<br>Centrality: {score:.2f}"
    )

node_trace = go.Scatter(
    x=node_x,
    y=node_y,
    mode="markers+text",
    text=list(G.nodes()),
    hovertext=node_text,
    hoverinfo="text",
    textposition="top center",
    marker=dict(
        size=25
    )
)

fig = go.Figure(
    data=[edge_trace, node_trace]
)

fig.update_layout(
    showlegend=False,
    xaxis=dict(showgrid=False, zeroline=False),
    yaxis=dict(showgrid=False, zeroline=False),
    height=600
)

st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Key Individuals
# -----------------------------

st.subheader("👤 Key Individuals")

ranking = sorted(
    centrality.items(),
    key=lambda x: x[1],
    reverse=True
)

result = pd.DataFrame(
    ranking,
    columns=["Person", "Centrality Score"]
)

st.dataframe(
    result,
    use_container_width=True
)

# -----------------------------
# Raw Data
# -----------------------------

st.subheader("📊 Source Data")

st.dataframe(
    df,
    use_container_width=True
)
