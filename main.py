import random as rd
import numpy as np
import math



class Qubit:
    def __init__(self,scalar0,scalar1):
        self.scalars = np.array([[scalar0],[scalar1]])
        

class QuantumCircuit:
    
    def __init__(self,n_qubits):
        
        self.qubits = []
        for _ in range(n_qubits):
            
            self.qubits.append(Qubit(complex(1,0),complex(0,0)))
        
    
    def x(self,q_id):
        self.qubits[q_id].scalars = np.array([[0,1],[1,0]]) @ self.qubits[q_id].scalars
        
    def h(self,q_id):
        self.qubits[q_id].scalars = ((1/math.sqrt(2)) * np.array([[1,1],[1,-1]])) @ self.qubits[q_id].scalars

        
    def measure_all(self):
        out = ""
        id = 0
        for qubit in self.qubits:
            prob0 = (abs(qubit.scalars[0]) ** 2)
            prob1 = (abs(qubit.scalars[1]) ** 2)
            
            if math.isclose((prob0 + prob1),1,rel_tol=0,abs_tol=1e-5):
                if rd.random() > prob0:
                    out += "1"
                    self.qubits[id] = Qubit(complex(0,0),complex(1,0))
                else:
                    out += "0"
                    self.qubits[id] = Qubit(complex(1,0),complex(0,0))
            
            else:
                print("Err, Probs dont add up")
                return None
            
            id += 1
            
        print(out)
            




qc = QuantumCircuit(2)


qc.h(0)
qc.h(1)

qc.measure_all()
    
    
    
    


