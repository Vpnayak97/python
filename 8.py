<<<<<<< HEAD
from bokeh.plotting import figure, output_file, show

x = [1,2,3,4,5]
y = [2,4,6,8,10]
output_file('line.html')
fig = figure(title='Line plot', x_axis_label='x', y_axis_label='y')
fig.line(x, y)
show(fig)

# Program 2: Patch Plot
p = figure(min_width=800, min_height=200)
p.patch(x=[1,3,2,4], y=[2,3,5,7], color='green')
output_file('patch.html')
show(p)

# Program 3: Area Plot
p = figure(min_width=800, min_height=400)
x = [1,2,5,7,9]
y1 = [2,5,4,6,8]
y2 = [5,9,11,12,15]
p.varea(x=x, y1=y1, y2=y2)
output_file('area.html')
show(p)

# Program 4: Plot with Legend
import numpy as np
from bokeh.plotting import figure, output_file, show
x = np.linspace(0,4*np.pi,100)
y = np.sin(x)
p = figure()
p.circle(x,y, legend_label="sin(x)")
p.line(x,y, legend_label="sin(x)")
p.line(x,2*y, legend_label="2*sin(x)", line_dash=[10,5], line_color='orange', line_width=2)
p.square(x,3*y, legend_label="3*sin(x)", fill_color=None, line_color='green')
p.line(x,3*y, legend_label="3*sin(x)", line_color='green')
p.legend.location='bottom_left'
output_file('Rectangle.html')
=======
from bokeh.plotting import figure, output_file, show

x = [1,2,3,4,5]
y = [2,4,6,8,10]
output_file('line.html')
fig = figure(title='Line plot', x_axis_label='x', y_axis_label='y')
fig.line(x, y)
show(fig)

# Program 2: Patch Plot
p = figure(min_width=800, min_height=200)
p.patch(x=[1,3,2,4], y=[2,3,5,7], color='green')
output_file('patch.html')
show(p)

# Program 3: Area Plot
p = figure(min_width=800, min_height=400)
x = [1,2,5,7,9]
y1 = [2,5,4,6,8]
y2 = [5,9,11,12,15]
p.varea(x=x, y1=y1, y2=y2)
output_file('area.html')
show(p)

# Program 4: Plot with Legend
import numpy as np
from bokeh.plotting import figure, output_file, show
x = np.linspace(0,4*np.pi,100)
y = np.sin(x)
p = figure()
p.circle(x,y, legend_label="sin(x)")
p.line(x,y, legend_label="sin(x)")
p.line(x,2*y, legend_label="2*sin(x)", line_dash=[10,5], line_color='orange', line_width=2)
p.square(x,3*y, legend_label="3*sin(x)", fill_color=None, line_color='green')
p.line(x,3*y, legend_label="3*sin(x)", line_color='green')
p.legend.location='bottom_left'
output_file('Rectangle.html')
>>>>>>> d1f03595d9ef259d5fa5c201d76a15df9068a701
show(p)