inputs=[1,2,3]  # let's say these are the outputs from the previous layer of neurons
weights=[0.2, 0.8, -0.5]  # for each neuron, weights are defined for each of the inputs fed into that neuron. It is crucial for determining the importance of the respective input data.
bias = 3 # for each neuron, bias is single. It is crucial for calculating the output value from the neuron.

# first step for a neuron is to add up the inputs times their respective weights and the bias
output=0
for i, w in zip(inputs, weights):
    output+=i*w
output+=bias
print(output)
