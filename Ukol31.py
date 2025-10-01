import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Funkce pro vykreslení bodů na kružnici
def draw_circle(center, radius, num_points, color):
    # Vytvoření bodů na kružnici
    angles = np.linspace(0, 2 * np.pi, num_points, endpoint=False)
    x = center[0] + radius * np.cos(angles)
    y = center[1] + radius * np.sin(angles)
    
    # Vytvoření grafu
    fig, ax = plt.subplots()
    ax.scatter(x, y, color=color)
    ax.set_aspect('equal', 'box')  # Udržet kruh proporciální
    ax.set_xlim(center[0] - radius - 1, center[0] + radius + 1)
    ax.set_ylim(center[1] - radius - 1, center[1] + radius + 1)
    ax.set_title(f'Body na kružnici s poloměrem {radius} a {num_points} body')

    # Ukázání grafu
    st.pyplot(fig)

# Streamlit aplikace
def app():
    st.title("Vykreslení bodů na kružnici")
    
    # Zadání vstupních hodnot
    center_x = st.number_input("X souřadnice středu", value=0)
    center_y = st.number_input("Y souřadnice středu", value=0)
    radius = st.number_input("Poloměr kruhu", min_value=1, value=5)
    num_points = st.number_input("Počet bodů na kruhu", min_value=3, value=10)
    color = st.color_picker("Barva bodů", value='#FF6347')
    
    # Když uživatel klikne na tlačítko, vykreslíme kruh
    if st.button('Vykreslit body'):
        center = (center_x, center_y)
        draw_circle(center, radius, num_points, color)

# Spuštění aplikace
if __name__ == "__main__":
    app()
