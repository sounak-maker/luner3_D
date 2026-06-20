import numpy as np
import plotly.graph_objects as go
stars_x = np.random.randint(0, 300, 300)
stars_y = np.random.randint(0, 300, 300)
stars_z = np.random.randint(20, 40, 300)

# Create Moon-like terrain
x = np.linspace(-20, 20, 300)
y = np.linspace(-20, 20, 300)

X, Y = np.meshgrid(x, y)

# Base terrain
Z = np.sin(np.sqrt(X**2 + Y**2))*2

# Craters
Z -= 8*np.exp(-((X+5)**2 + (Y+5)**2)/10)
Z -= 12*np.exp(-((X-8)**2 + (Y-2)**2)/15)
Z -= 6*np.exp(-((X+10)**2 + (Y-8)**2)/8)

# Create Figure
fig = go.Figure(
    data=[
  go.Surface(
    z=Z,
    colorscale=[
        [0, "black"],
        [0.3, "dimgray"],
        [0.6, "gray"],
        [1, "white"]
    ],
    hovertemplate="Elevation: %{z:.2f}<extra></extra>"
)
    ]
)
fig.add_scatter3d(
    x=stars_x,
    y=stars_y,
    z=stars_z,
    mode="markers",
    marker=dict(size=1),
    name="Stars"
)

# Landing Sites
fig.add_scatter3d(
    x=[150],
    y=[150],
    z=[5],
    mode="markers+text",
    text=["Chandrayaan-3"],
    textposition="top center"
)

fig.add_scatter3d(
    x=[100],
    y=[100],
    z=[5],
    mode="markers+text",
    text=["Apollo 11"],
    textposition="top center"
)

# Crater Labels
fig.add_scatter3d(
    x=[180],
    y=[200],
    z=[-10],
    mode="text",
    text=["Tycho Crater"]
)

fig.add_scatter3d(
    x=[80],
    y=[220],
    z=[-10],
    mode="text",
    text=["Copernicus Crater"]
)

# Layout
fig.update_layout(
    title="AI Powered Virtual Lunar Surface Explorer",
    width=1200,
    height=800,
    paper_bgcolor="black",
    font=dict(color="white"),

    scene=dict(
        camera=dict(
            eye=dict(
                x=1.5,
                y=1.5,
                z=0.8
            )
        )
    )
)
fig.write_html("moon_explorer.html")
fig.show()