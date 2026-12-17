import random as rd
import numpy as np
import math


class Qubit:
    
    def __init__(self,scalar0,scalar1):
        self.scalars = np.array([[scalar0],[scalar1]])
        
    def measure(self):
        prob_0 = (abs(self.scalars[0]) **2)
        prob_1 = (abs(self.scalars[1]) **2)
        
        if math.isclose((prob_0+prob_1),1,rel_tol=0,abs_tol=1e-5):
            if rd.random() > prob_0:
                return(1)
            else:
                return(0)
        
        else:
            print("Err, Probabilities dont add up")





X = np.array([[0,1],[1,0]])
H = (np.array([[1,1],[1,-1]]) * (1/math.sqrt(2)))


q = Qubit(complex(1,0),complex(0,0))

q.scalars = H @ q.scalars
q.scalars = H @ q.scalars

print(q.scalars)
print(q.measure())

