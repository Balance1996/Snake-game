#import turtle and screen
from turtle import Turtle,Screen
from snakeart import img,gameover
import random

screen = Screen()
screen.setup(width=800,height=600) # 800/2-(20+20/2) xcor range it to 400-20=380 
screen.bgcolor("black")
screen.tracer(0)
print(img)
screen.title("My Snake Game")
score=0
segment_parts=[] #get those 3 fused object parts
for segment in range(3):# loop for 3 square objects then append them
    segment =Turtle()
    segment.shape("square")
    segment.color("green")
    segment.speed("fastest")
    segment.shapesize(stretch_wid=1, stretch_len=1)
    segment.penup()
    segment_parts.append(segment)
    segment.goto(0, 0)

starting_pos=[(0,0),(-20,0),(-40,0)]
for segment, coord in zip(segment_parts, starting_pos):
    segment.goto(coord[0],coord[1])
    
#collision logic
def eval_collision():
    head_pos = segment_parts[0].position()
    head_xcor = head_pos[0]
    head_ycor = head_pos[1]
    global score
    if head_xcor>=380:
        print("Gameover.You have collided with the right wall.")
        print(f'The final score is {score}.')
        print(gameover)
        return True
    elif head_xcor<=-380:
        print("Gameover.You have collided with the left wall.")
        print(f'The final score is {score}.')
        print(gameover)
        return True
    elif head_ycor>=280:
        print("Gameover.You have collided with the upper wall.")
        print(f'The final score is {score}.')
        print(gameover)
        return True
    elif head_ycor<=-280:
        print("Gameover. You collided with the lower wall.")
        print(f'The final score is {score}.')
        print(gameover)
        return True
    # body-tail collision logic
    print("Total segments:", len(segment_parts))
    print("Head position:", segment_parts[0].position())
    for index in range(1, len(segment_parts)):
        body_distance=segment_parts[0].distance(segment_parts[index])
        print(f"Segment {index}: distance = {body_distance}")
        if body_distance < 15: #less than 20 is overlapping
            print("Overlapping. Gameover.")
            print(f'The final score is {score}')
            print(gameover)
            return True
    return False
    
        
def relocate_food():
    # 800/2-(20+20/2) xcor range it to 400-20=380  approx it to 360
    #600/2-(20+20/2) ycor range it  to 300-20=280 approx it to 260
    #collision logic with food and snake body
    valid_pos=False
    while not valid_pos:
        food_horizon = random.randrange(-360, 361, 20)
        food_vertical = random.randrange(-260, 261, 20)
    
        feast_pos = (food_horizon, food_vertical)
        feast.penup()
        feast.goto(feast_pos)
        all_pos = []
   
        for segment in segment_parts:
            all_pos.append(segment.position())

        if feast_pos not in all_pos:
            valid_pos=True
            
def food_collision(aux_tail):
    feast_headdist = segment_parts[0].distance(feast)
    global score
    if feast_headdist < 15:
        score+=1
        scoreboard.clear()
        scoreboard.write(f"Score:{score}")
        new_seg = Turtle()
        new_seg.shape("square")
        new_seg.color("green")
        new_seg.penup()
        new_seg.goto(aux_tail)
        segment_parts.append(new_seg)
        relocate_food()
# assigning snake movement
def move_snake():
    aux_tail = segment_parts[-1].position()  # Save old tail position

    for index in range(len(segment_parts) - 1, 0, -1):
        new_x = segment_parts[index - 1].xcor()
        new_y = segment_parts[index - 1].ycor()
        segment_parts[index].goto(new_x, new_y)
    screen.update()
    segment_parts[0].forward(20)

    collision_flagged = eval_collision()

    if not collision_flagged:
        food_collision(aux_tail)
        screen.ontimer(move_snake, 250)
    


    
        

    
    
   
def glid_up():
    segment_parts[0].setheading(90)



def glid_down():
    segment_parts[0].setheading(270)



def glif_west():
    segment_parts[0].setheading(180)


def glif_east():
    segment_parts[0].setheading(0)


   

screen.listen()
screen.onkey(glid_up,"w")
screen.onkey(glid_down,"s")
screen.onkey(glif_west,"a")
screen.onkey(glif_east,"d")


#after certain movement
#food logic
feast=Turtle() #automatically goto(0,0)
feast.shapesize(stretch_wid=0.5, stretch_len=0.5)
relocate_food()
feast.hideturtle()

feast.shape("circle")
feast.color("white")
feast.penup()
feast.showturtle()
ALIGNMENT="center"
FONT=("Courier",12,"normal")
scoreboard = Turtle()
scoreboard.hideturtle()
scoreboard.penup()
scoreboard.color("white")
scoreboard.goto(0, 260)
scoreboard.write(f'Score:{score}',align=ALIGNMENT,font=FONT)
move_snake()



screen.mainloop()
screen.exitonclick()
