from turtle import Turtle
MOVE_DISTANCE=20

UP=90
DOWN=270
LEFT=180
RIGHT=0

X_LOC=[0,-20,-40]
class Snake:
    def __init__(self):
        self.segments=[]
        self.Create_snake()
        self.head=self.segments[0]

    def Create_snake(self):
        for position in X_LOC:
            self.add_segment((position,0))

    def add_segment(self,position):
        snake=Turtle()
        snake.shape("square")
        snake.color("white")
        snake.penup()
        snake.goto(position)
        self.segments.append(snake) 

    def extend(self):
        self.add_segment(self.segments[-1].position())          

    def Move(self):
        for seg in range(len(self.segments)-1,0,-1):
            new_x=self.segments[seg-1].xcor()
            new_y=self.segments[seg-1].ycor()
            self.segments[seg].goto(new_x,new_y)
        self.head.forward(MOVE_DISTANCE)      # self.segments[0].

    def reset(self):
        for seg in self.segments:
            seg.goto(1000,1000)
        self.segments.clear()
        self.Create_snake()
        self.head=self.segments[0]

    def Up(self):
        if self.head.heading() !=DOWN:
            self.head.setheading(UP)           #self.segments[0].heading(UP)
    def Right(self):
        if self.head.heading() !=LEFT:
            self.head.setheading(RIGHT)           
    def Left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)           
    def Down(self):
        if self.head.heading() !=UP:
            self.head.setheading(DOWN)           
              