def nn01() -> None:
    print("nn01 ist running")
    try:
        import torch
        import torch.nn as nn
        import torch.optim as optim
    except ModuleNotFoundError as exc:
        raise ModuleNotFoundError(
            "Torch ist in der aktuell verwendeten Python-Umgebung nicht installiert. "
            "Starte mit der .venv oder via 'poetry run'."
        ) from exc

    inputs = torch.tensor(
        [
            [22, 25],
            [25, 35],
            [47, 80],
            [52, 95],
            [46, 82],
            [56, 90],
            [23, 27],
            [30, 50],
            [40, 60],
            [39, 57],
            [53, 95],
            [48, 88],
        ],
        dtype=torch.float32,
    )
    labels = torch.tensor(
        [[0], [0], [1], [1], [1], [1], [0], [1], [1], [0], [1], [1]],
        dtype=torch.float32,
    )

    model = nn.Sequential(nn.Linear(inputs.shape[1], 1), nn.Sigmoid())
    optimizer = optim.SGD(model.parameters(), lr=0.001)
    criterion = nn.BCELoss()

    for _ in range(100):
        optimizer.zero_grad()
        loss = criterion(model(inputs), labels)
        loss.backward()
        optimizer.step()

import torch
import torch.nn as nn
import torch.optim as optim

class NeuralNetwork(torch.nn.Module):
    def __init__(self, num_inputs, num_outputs):
        super().__init__()
        self.layers = torch.nn.Sequential(
            # 1st hidden layer
            torch.nn.Linear(num_inputs, 30),
            torch.nn.ReLU(),
            # 2nd hidden layer
            torch.nn.Linear(30, 20),
            torch.nn.ReLU(),
            # output layer
            torch.nn.Linear(20, num_outputs),
        )

    def forward(self, x):
        logits = self.layers(x)
        return logits


def main() -> None:
    print("Projekt02 template is running")
    nn01()
    model = NeuralNetwork(50, 3)
    print(model)
    num_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print("Total number of trainable model parameters:", num_params)
    print(model.layers[0].weight)
    print(model.layers[0].weight.shape)


if __name__ == "__main__":
    main()
