import torch
from torch import nn


# i) Matrix multiplication and column-wise mean
x = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
print("x @ x:")
print(x @ x)
print("x.mean(dim=0):")
print(x.mean(dim=0))

# ii) Compute the gradient of y with respect to t
t = torch.tensor(3.0, requires_grad=True)
y = 2 * t**2 + 5 * t
y.backward()

print("y:", y.item())
print("dy/dt = 4t + 5; at t = 3, t.grad =", t.grad.item())

# iii) Count the learnable parameters in a linear layer
layer = nn.Linear(4, 3)
learnable_parameters = sum(
    parameter.numel()
    for parameter in layer.parameters()
    if parameter.requires_grad
)

print("nn.Linear(4, 3) weight shape:", tuple(layer.weight.shape))
print("Learnable parameters:", learnable_parameters)
