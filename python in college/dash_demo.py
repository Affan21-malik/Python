from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    html.H1("My First Dashboard"),
    html.P("Dash is working successfully!")
])

if __name__ == '__main__':
    app.run(debug=True)