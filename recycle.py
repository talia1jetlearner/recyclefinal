import pgzrun
import random

WIDTH= 800
HEIGHT= 600
CENTREX= WIDTH/2
CENTREY= HEIGHT/2
CENTRE=(CENTREX,CENTREY)
FINALLVL=6
STARTSPEED=10
ITEMS= ["battery","chips","bag"]

game_over= False
game_complete= False
current_lvl=1
items= []
animations= []



def draw():
    global game_over , game_complete , items
    screen.clear()
    screen.blit("bg",(0,0))
    if game_over:
        display_message("Gameover","Try again")

    elif game_complete:
        display_message("Congrats","You won")
    
    else:
        for i in items:
            i.draw()

def update():
    global items
    if len(items)==0:
        items=make_item(current_lvl)


def make_item(no_extra_items):
    items_to_create= get_option_to_create(no_extra_items)
    new_items= create_item(items_to_create)
    layout_items(new_items)
    animate_items(new_items)
    return new_items


def get_option_to_create(no_extra_items):
    items_to_create= ["paper"]
    for i in range(0,no_extra_items):
        random_object=random.choice(ITEMS)
        items_to_create.append(random_object)
    return items_to_create


def create_item(items_to_create):
    new_items= []
    for i in items_to_create:
        item= Actor(i)
        new_items.append(item)
    return new_items

     

def layout_items(items_to_layout):
    no_gaps=len(items_to_layout)+1
    gap_size=WIDTH/no_gaps
    random.shuffle(items_to_layout)
    for index, item in enumerate(items_to_layout):
        new_x_pos= (index+1)* gap_size
        item.y= 0
        item.x= new_x_pos    

def animate_items(items_to_animate):
    global animations
    for i in items_to_animate:
        duration=STARTSPEED-current_lvl
        i.anchor= ("center","bottom")
        animation= animate(i,duration=duration, on_finished=handle_gameover,y=HEIGHT)
        animations.append(animation)
    



def handle_gameover():
    global game_over
    game_over = True


def on_mouse_down(pos):
    global items 
    for i in items:
        if i.collidepoint(pos):
            if "paper" in i.image:
                handle_game_complete()
            else:
                handle_gameover()


def handle_game_complete():
    global game_complete,animations,current_lvl,items
    stop_animations(animations)
    if current_lvl== FINALLVL:
        game_complete = True
    else:
        current_lvl+=1
        items= []
        animations=[]


def stop_animations(animations_to_stop):
    for i in animations_to_stop:
        if i.running:
            i.stop()


def display_message(heading_text,subheading_text):
    screen.draw.text(heading_text, fontsize= 60, center= CENTRE, color="white")
    screen.draw.text(subheading_text, fontsize=60,center= (CENTREX,CENTREY+30),color="white")




pgzrun.go()
