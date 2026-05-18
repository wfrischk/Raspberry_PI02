def _dataset():
    import torch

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
    return inputs, labels


def nn01() -> None:
    print("nn01 ist running")
    try:
        import torch.nn as nn
        import torch.optim as optim
    except ModuleNotFoundError as exc:
        raise ModuleNotFoundError(
            "Torch ist in der aktuell verwendeten Python-Umgebung nicht installiert. "
            "Starte mit der .venv oder via 'poetry run'."
        ) from exc

    inputs, labels = _dataset()
    model = nn.Sequential(nn.Linear(inputs.shape[1], 1), nn.Sigmoid())
    optimizer = optim.SGD(model.parameters(), lr=0.001)
    criterion = nn.BCELoss()

    for _ in range(100):
        optimizer.zero_grad()
        loss = criterion(model(inputs), labels)
        print(loss.backward())
        optimizer.step()
    print("fertig durchgelaufen")


def main() -> None:
    print("Projekt02 template is running")
    nn01()


if __name__ == "__main__":
    main()
