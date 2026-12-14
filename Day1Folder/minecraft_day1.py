# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
################# Function Section #############################
# Function to teleport agent to me
def Teleport():
    agent.teleport_to_player()

def Forward(steps):
    agent.move(FORWARD, steps)

def Backward(steps):
    agent.move(BACK, steps)

def Left(steps):
    agent.move(LEFT, steps)

def Right(steps):
    agent.move(RIGHT, steps)

def Up(steps):
    agent.move(UP, steps)

def Down(steps):
    agent.move(DOWN, steps)

def TurnLeft():
    agent.turn(TurnDirection.LEFT)

def TurnRight():
    agent.turn(TurnDirection.RIGHT)


player.on_chat("tp", Teleport)
player.on_chat("fw", Forward)
player.on_chat("bk", Backward)
player.on_chat("lf", Left)
player.on_chat("rg", Right)
player.on_chat("up", Up)
player.on_chat("dw", Down)
player.on_chat("tl", TurnLeft)
player.on_chat("tr", TurnRight)

def ObstacleCourse():
    agent.move(FORWARD, 4)
    agent.move(LEFT, 4)
    agent.move(FORWARD, 3)
    for i in range(3):
        agent.move(UP, 1)
        agent.move(FORWARD, 1)
    agent.move(FORWARD, 1)
    for i in range(3):
        agent.move(FORWARD,1)
        agent.move(DOWN,1)

player.on_chat("obs", ObstacleCourse)

################## On Chat Commands Section #####################
