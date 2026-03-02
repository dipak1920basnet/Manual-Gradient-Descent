import numpy as np 
import matplotlib.pyplot as plt

class GradientDescent:
    def __init__(self, x, y):
        self.x = x
        self.y = y 

    @staticmethod
    def f(x,y):
        return x**2 + y**2
    
    @staticmethod
    def gradient(x,y):
        return np.array([2*x,2*y])

    @staticmethod
    def plot_contour(start, end, box):
        X = np.linspace(start, end, box)
        Y = np.linspace(start, end, box)
        X, Y = np.meshgrid(X,Y)
        Z = GradientDescent.f(X,Y)
        plt.contour(X,Y,Z,levels=20, cmap="viridis")
        plt.xticks(np.arange(start, end+1, 1))   # grid every 1 unit
        plt.yticks(np.arange(start, end+1, 1))
        plt.grid(True, which='both', linewidth=0.5, alpha=0.3)

    def gradient_descent(self, lr=0.7, steps=50):
        history = []
        x = self.x 
        y = self.y

        for i in range(steps):
            grad = GradientDescent.gradient(x,y)
            step_x = -lr * grad[0]
            step_y = -lr * grad[1]
            history.append((x,y, step_x, step_y))
            # if abs(x) < 1e-6 and abs(y) < 1e-6:
            #     break
            x += step_x
            y += step_y
        return history
    
    def plot_quiver_contour(self, start, end, box, history):
        GradientDescent.plot_contour(start, end, box)
        # history = self.gradient_descent()
        for x,y, step_x, step_y in history:
            # grad = GradientDescent.gradient(x,y)
            if x < 0 and y < 0:
            #     break
                plt.quiver(x,y,-step_x, -step_y,
                        angles='xy', 
                        scale_units='xy',
                        scale=3,
                        width = 0.003)
                continue
            plt.quiver(x,y,step_x, step_y,
                       angles='xy', 
                       scale_units='xy',
                       scale=3,
                       width = 0.003)
            
        plt.axhline(0, color="black")
        plt.axvline(0, color="black")
        plt.xlim(start,end)
        plt.ylim(start,end)
        # plt.grid()
        plt.show()

x0, y0 = 2,3
x1, y1 = 7,8
first = GradientDescent(x0, y0)
second = GradientDescent(x1, y1)
third = GradientDescent(10,12)

# first.plot_quiver_contour(-15,15,100)
# second.plot_quiver_contour(-15,15,100)
third.plot_quiver_contour(-20,20,200,third.gradient_descent())