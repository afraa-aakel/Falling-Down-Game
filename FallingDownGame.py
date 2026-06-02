#import libraries..............
import turtle
import time
import random

#set up the screen...............
wn= turtle.Screen()
wn.title("Falling Down")
wn.bgpic("background.gif")
wn.setup(width=800, height=600)
wn.tracer(0)

#set the shapes images...................
wn.register_shape("squirrel_right.gif")
wn.register_shape("squirrel_left.gif")
wn.register_shape("hunter.gif")
wn.register_shape("nut.gif")

#create the player...........
player= turtle.Turtle()
player.penup()
player.shape("squirrel_right.gif")
player.goto(0,-250)
player.direction="stop"

#player directions.............
def go_left():
    player.direction="left"
def go_right():
    player.direction="right"

#move the player............
def move_player():
    if player.direction=="left":
        x= player.xcor()-3
        player.setx(x)
        player.shape("squirrel_left.gif")
    if player.direction=="right":
        x= player.xcor()+3
        player.setx(x)
        player.shape("squirrel_right.gif")

#edge collide..............
def edge_collide():
    if player.xcor()<-390:
        player.setx(-390)
    elif player.xcor()>390:
        player.setx(390)

#keyboard bindings.............
wn.listen()
wn.onkeypress(go_left,"Left")
wn.onkeypress(go_right,"Right")

#go to random position...........
def go_to_random():
    x= random.randint(-390,390)
    y= random.randint(255,385)
    return x,y

#create the fruit players..........
fruits=[]
for _ in range (10):
    fruit= turtle.Turtle()
    fruit.shape("nut.gif")
    fruit.penup()
    x,y= go_to_random()
    fruit.goto(x,y)
    fruits.append(fruit)

#move the fruit players...............
def move_fruit():
    for fruit in fruits:
        y=fruit.ycor()-3
        fruit.sety(y)
        if fruit.ycor()< -290:
            x,y= go_to_random()
            fruit.goto(x,y)

#collide with fruit.........
score=0
def collide_fruit():
    global score
    for fruit in fruits:
        if fruit.distance(player)<40:
            x,y= go_to_random()
            fruit.goto(x,y)
            score= score+1

#create the bad turtle..........
enemies=[]
#def create_enemy():
for _ in range(10):
    enemy= turtle.Turtle()
    enemy.penup()
    enemy.shape("hunter.gif")
    x,y= go_to_random()
    enemy.goto(x,y)
    enemies.append(enemy)

#move the enemies...........
def move_enemy():
    for enemy in enemies:
        enemy.sety(enemy.ycor()-3)
        if enemy.ycor()<= -290:
            x,y= go_to_random()
            enemy.goto(x,y)

#collide with enemies..............
lives=3
def enemy_collide():
    global lives
    for enemy in enemies:
        if enemy.distance(player)<40:
            x,y= go_to_random()
            enemy.goto(x,y)
            lives=lives-1
            #stop checking after one hit
            break
            
#create score turtle pen................
pen_score= turtle.Turtle()
pen_score.penup()
pen_score.hideturtle()
pen_score.goto(-180,250)

#create lives turtle pen................
pen_lives= turtle.Turtle()
pen_lives.penup()
pen_lives.hideturtle()
pen_lives.goto(200,250)

#update score pen...............
def update_score_pen():
    pen_score.clear()
    pen_score.write("Score: {}".format(score),align="center", font=("Courier",26,"bold"))

#update lives pen...............
def update_lives_pen():
    pen_lives.clear()
    pen_lives.write("Lives: {}".format(lives),align="center", font=("Courier",26,"bold"))

#create game_over pen.................
pen_game_over= turtle.Turtle()
pen_game_over.penup()
pen_game_over.hideturtle()
pen_game_over.goto(-250,0)
pen_game_over.color("red")

#start new game function..........
game_over= False
def start_new_game():
    global score,lives, game_over
    score=0
    lives=3
    game_over= False
    player.goto(0,-250)
    player.direction="stop"

    #optional but recommended..Rest fruits and enemies when a new game starts
    for fruit in fruits:
        x,y= go_to_random()
        fruit.goto(x,y)
    for enemy in enemies:
        x,y= go_to_random()
        enemy.goto(x,y)

    pen_game_over.clear()
    update_score_pen()
    update_lives_pen()
    game_loop()

#reset the game function..........
def reset_Game():
    global game_over
    #prevent multiple game_over calls
    if game_over:
        return
    
    game_over= True
    pen_game_over.clear()
    pen_game_over.write("Game Over, your score was {}".format(score), font=("Courier",24, "bold"))
    wn.ontimer(start_new_game,2000)

#game loop...............
def game_loop():
    try:
        if game_over:
            return
        if lives<=0:
            reset_Game()
            return
        wn.update()
        move_player()
        edge_collide()
        move_fruit()
        move_enemy()
        collide_fruit()
        enemy_collide()
        update_score_pen()
        update_lives_pen()
        wn.ontimer(game_loop,20)
    except turtle.Terminator:
        pass
game_loop()
wn.mainloop()
