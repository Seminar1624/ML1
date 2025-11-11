import matplotlib.pyplot as plt

def f(x):
    return (x+3)**2

def df(x):
    return 2*(x+3)


x=float(input("Enter start point : "))
lr=float(input("Enter learning rate : "))
steps=int(input("Enter Number of steps : "))

points=[(x,f(x))]

for i in range (steps):
    grad=df(x)
    x=x-lr*grad
    print(f"Step : {i+1} x :{x:.4f} f(x) : {f(x):4f} df(x): {df(x):4f}")
    points.append((x,f(x)))


x_plot,y_plot=zip(*points)
plt.plot(x_plot,y_plot,'o-',color='blue')
plt.xlabel('X')
plt.ylabel('f(x)')
plt.show()


