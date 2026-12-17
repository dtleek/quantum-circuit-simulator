import random as rd
import numpy as np


class qubit:
    def __init__(self,scaler0,scaler1):
        self.scalers = np.array([scaler0,scaler1])
        
    def measure(self):
        prob_0 = (abs(self.scalers[0]) **2)
        prob_1 = (abs(self.scalers[1]) **2)
        
        if prob_0 + prob_1 == 1:
            if rd.random() > prob_0:
                return(1)
            else:
                return(0)
        
        else:
            print("Err, Probabilities dont add up")


q = qubit(complex(0,0),complex(1,0))


print(q.measure())
