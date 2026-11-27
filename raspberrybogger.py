import random
import time
from sense_hat import SenseHat
sense= SenseHat()
snake_color=[255, 0, 255]
food_color=[165, 42, 42]
def create_food(snake):
     while True:
          food = (random.randint(0,7), random.randint(0,7))
          if food not in snake:
               return food
direction = (1,0)
def Change_direction(event):
    global direction
    if event.direction=="Up" and direction != (0,1):
        direction=(0,-1)
    elif event.direction=="Down" and direction !=(0,-1):
        direction=(0,1)
    elif event.direction=="Left" and direction !=(1,0):
            direction=(-1,0)
    elif event.direction=="Right" and direction !=(1,0):
            direction=(1,0)
            
sense.stick.direction_any= Change_direction
while True: 
    snake=[(4,4),(3,4),(2,4)]  #front middle and end
    direction=(1,0)
    food=create_food(snake)
    gameover=False
    while not gameover:
        head_x,head_y=snake[0] #this one initial position
        dx,dy = direction
        new_head= (head_x+dx,head_y+dy)
        if not (0<=new_head[0]<=7 and 0<=new_head[1]<=7):
            gameover=True
            break
        snake.insert(0,new_head) 
        if new_head==food:
            food=create_food(snake)
        else:
            snake.pop() #take it out
        sense.clear()
        for x,y in snake:
            sense.set_pixel(x,y,snake_color)
        sense.set_pixel(food[0],food[1],food_color)
        time.sleep(0.3)
    sense.show_letter("x")
    time.sleep(1)
    sense.clear()
    time.sleep(0.5)
