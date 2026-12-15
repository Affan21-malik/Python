import plotly.express as px

data = {
    "Name": ["A", "B", "C", "D"],
    "Marks": [80, 90, 75, 95]
}

fig = px.bar(data, x="Name", y="Marks", title="Student Marks")
fig.show()