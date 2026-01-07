import numpy as np

inputs=[1, 2, 3, 2.5]
weights=[
    [0.2, 0.8, -0.5, 1.0], # weights for neuron 1
    [0.5, -0.91, 0.26, -0.5], # weights for neuron 2
    [-0.26, -0.27, 0.17, 0.87]
]
biases = [
            2,
            3,
            0.5
        ]

output = np.dot(weights, inputs) + biases # first keep weights then inputs, later you will realise

print(output)