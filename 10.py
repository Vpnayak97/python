<<<<<<< HEAD
import pandas as pd
import plotly.express as px

runs_scored = pd.read_csv('AusVsInd.csv')
fig = px.line(runs_scored, x='Overs', y=['AUS','IND'], markers=True)
fig.update_layout(title='Australia vs India ODI Match', xaxis_title='OVERS', yaxis_title='RUNS', legend_title='Country')
fig.show()

# Program 2: Choropleth Map of India Population using Plotly
import json
import pandas as pd
import plotly.express as px

india_states = json.load(open("states_india.geojson","r"))
df = pd.read_csv("india_census.csv")
state_id_map = {}
for feature in india_states["features"]:
    feature["id"] = feature["properties"]["state_code"]
    state_id_map[feature["properties"]["st_nm"]] = feature["id"]

df["Density"] = df["Density[a]"].apply(lambda x: int(x.split("/")[0].replace(",","")))
df["id"] = df["State or union territory"].apply(lambda x: state_id_map[x])

fig = px.choropleth(
    df,
    locations="id",
    geojson=india_states,
    color="Population",
    hover_name="State or union territory",
    hover_data=["Density","Sex ratio","Population"],
    title="India Population Statewise"
)
fig.update_geos(fitbounds="locations", visible=False)
=======
import pandas as pd
import plotly.express as px

runs_scored = pd.read_csv('AusVsInd.csv')
fig = px.line(runs_scored, x='Overs', y=['AUS','IND'], markers=True)
fig.update_layout(title='Australia vs India ODI Match', xaxis_title='OVERS', yaxis_title='RUNS', legend_title='Country')
fig.show()

# Program 2: Choropleth Map of India Population using Plotly
import json
import pandas as pd
import plotly.express as px

india_states = json.load(open("states_india.geojson","r"))
df = pd.read_csv("india_census.csv")
state_id_map = {}
for feature in india_states["features"]:
    feature["id"] = feature["properties"]["state_code"]
    state_id_map[feature["properties"]["st_nm"]] = feature["id"]

df["Density"] = df["Density[a]"].apply(lambda x: int(x.split("/")[0].replace(",","")))
df["id"] = df["State or union territory"].apply(lambda x: state_id_map[x])

fig = px.choropleth(
    df,
    locations="id",
    geojson=india_states,
    color="Population",
    hover_name="State or union territory",
    hover_data=["Density","Sex ratio","Population"],
    title="India Population Statewise"
)
fig.update_geos(fitbounds="locations", visible=False)
>>>>>>> d1f03595d9ef259d5fa5c201d76a15df9068a701
fig.show()