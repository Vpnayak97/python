<<<<<<< HEAD
import plotly.graph_objects as go
import numpy as np

x = np.linspace(-5,5,100)
y = np.linspace(-5,5,100)
x, y = np.meshgrid(x, y)
z = np.sin(np.sqrt(x**2 + y**2))

fig = go.Figure(data=[go.Surface(z=z, x=x, y=y)])
fig.update_layout(scene=dict(
    xaxis_title='X Axis',
    yaxis_title='Y Axis',
    zaxis_title='Z Axis'),
    margin=dict(l=0, r=0, b=0, t=40),
    title='3D Surface Plot of sin(sqrt(x^2 + y^2))')
fig.show()

# Program 2: 3D Line Plot of Asian Countries using Plotly Express
import plotly.express as px
df = px.data.gapminder().query("continent=='Asia'")
fig = px.line_3d(df, x="gdpPercap", y="pop", z="year", color='country', title='Economic Evolution of Asian Countries Over Time')
=======
import plotly.graph_objects as go
import numpy as np

x = np.linspace(-5,5,100)
y = np.linspace(-5,5,100)
x, y = np.meshgrid(x, y)
z = np.sin(np.sqrt(x**2 + y**2))

fig = go.Figure(data=[go.Surface(z=z, x=x, y=y)])
fig.update_layout(scene=dict(
    xaxis_title='X Axis',
    yaxis_title='Y Axis',
    zaxis_title='Z Axis'),
    margin=dict(l=0, r=0, b=0, t=40),
    title='3D Surface Plot of sin(sqrt(x^2 + y^2))')
fig.show()

# Program 2: 3D Line Plot of Asian Countries using Plotly Express
import plotly.express as px
df = px.data.gapminder().query("continent=='Asia'")
fig = px.line_3d(df, x="gdpPercap", y="pop", z="year", color='country', title='Economic Evolution of Asian Countries Over Time')
>>>>>>> d1f03595d9ef259d5fa5c201d76a15df9068a701
fig.show()