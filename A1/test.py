import torch

x = torch.tensor([[1, 2], [3, 4]])

mu, idx = torch.sum(x, dim = 0)
# mu /= x.shape[0]
print(mu)