import numpy as np
import matplotlib.pyplot as plt

def draw_heart():
    t = np.linspace(0, 2*np.pi, 100)
    x = 16 * np.sin(t)**3
    y = 13 * np.cos(t) - 5*np.cos(2*t) -2*np.cos(3*t)- np.cos(4*t)
    #Create a figure and axes
    plt.figure(figsize=(6,6)) #Ensure the heart is not distorted
    #plot the heart outline
    plt.plot(x,y,color='red',linewidth = 2)
    #Fill the inside of the heart
    plt.fill(x,y,color='red',alpha=0.9)#the alpha value adds transparency
    plt.title('A Heart Drawn with Matplotlib')
    plt.axis("equal")
    plt.axis("off")
    plt.grid(True)
    plt.show()
if __name__ == "__main__":
    draw_heart()