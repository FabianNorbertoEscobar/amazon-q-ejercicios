import matplotlib.pyplot as plt
import numpy as np

def initial_plot():
    plt.plot([0,1], [0,1],'k--',lw=2)
    plt.show()

def plt_coseno_con_labels():
    x = np.linspace(0, 2 * np.pi, 100)
    y = np.cos(x)

    plt.plot(x, y, label='cos(x)')
    plt.xlabel('x')
    plt.ylabel('cos(x)')
    plt.title('Gráfica de la función coseno')
    plt.legend()
    plt.grid(True)
    plt.show()

def plt_seno_con_labels():
    x = np.linspace(0, 2 * np.pi, 100)
    y = np.sin(x)

    plt.plot(x, y, label='sin(x)')
    plt.xlabel('x')
    plt.ylabel('sin(x)')
    plt.title('Gráfica de la función seno')
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_seno_and_coseno():
    x = np.linspace(0, 2 * np.pi, 100)
    y_sin = np.sin(x)
    y_cos = np.cos(x)

    plt.plot(x, y_sin, label='sin(x)')
    plt.plot(x, y_cos, label='cos(x)')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Gráficas de seno y coseno')
    plt.legend()
    plt.grid(True)
    plt.show()

initial_plot()
plt_coseno_con_labels()
plt_seno_con_labels()
plot_seno_and_coseno()
