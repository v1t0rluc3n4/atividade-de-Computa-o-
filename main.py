# main.py
# Convenience runner to generate and save the figures.
# The unit tests in test_module.py are imported here for convenience.

from medical_data_visualizer import draw_cat_plot, draw_heat_map

if __name__ == "__main__":
    fig1 = draw_cat_plot()
    fig2 = draw_heat_map()
    print("Figures created: catplot.png, heatmap.png")
