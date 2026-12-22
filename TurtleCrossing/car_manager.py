from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 5


class CarManager:
    def __init__(self):
        self.cars_list = []
        self.starting_moving_distance = STARTING_MOVE_DISTANCE
        
    def generate_car(self):
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            new_car = Turtle(shape='square')
            new_car.turtlesize(stretch_len=2, stretch_wid=1)
            new_car.penup()
            new_car.color(random.choice(COLORS))
            self.random_y = random.randint(-250, 250)
            new_car.goto(300, self.random_y)
            new_car.setheading(180)
            self.cars_list.append(new_car)

    def move_car(self):
        for car in self.cars_list:
            car.forward(self.starting_moving_distance)
    
    def increase_car_speed(self):
        self.starting_moving_distance += MOVE_INCREMENT