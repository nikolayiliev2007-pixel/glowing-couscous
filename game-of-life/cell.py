import matplotlib

class Cell:
    def __init__(self, x, y, alive=False):
        self.x = x
        self.y = y
        self.alive = alive

    def empty_or_fill(self):
        if(self.alive):
            return matplotlib.patches.Rectangle((self.x,self.y),1,1, color = "black")
        else:
            return matplotlib.patches.Rectangle((self.x,self.y),1,1, color = "white")

        
        


