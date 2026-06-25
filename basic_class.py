import turtle
import random
import time

screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("My Rainbow Spriral")

arrow = turtle.Turtle()
arrow.shape("turtle")
arrow.shapesize(1)  
arrow.speed(0)      

colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "magenta", "pink", "white"]

def start_spiral_animation(x, y):
    
    screen.onclick(None)
    
    
    first_color = random.choice(colors)
    arrow.color(first_color)
    time.sleep(0.1)  
    
  
    arrow.pendown()
    arrow.width(5)   
    
  
    
    angle = 35 
    distance = 1
    
    for i in range(150):
      
        rand_color = random.choice(colors)
        arrow.color(rand_color)
        
      
        arrow.forward(distance)
        arrow.right(angle)
        
      
        distance = distance + 2
        
      
        time.sleep(0.01)


print("Click directly on the window to start the arrow spiral!")
screen.onclick(start_spiral_animation)
screen.mainloop()