# MNIST MLP in NumPy

Small neural network for MNIST written with NumPy only, no ML library. Forward pass, backprop and gradient descent are done by hand.

This was an experiment I did during my [TM](https://github.com/Microcebe/TM) (Travail de Maturité).

Network: 784 inputs -> 10 hidden (ReLU) -> 10 outputs (softmax).

- `mnist_numpy.py`: training, accuracy check and a drawing pad to test your own digits (the drawing pad uses pywin32, so Windows only)
- `trained_params.pkl`: trained weights, loaded by default (the training call is commented out)
- `history/`: older versions

## Run

```
pip install -r requirements.txt
python mnist_numpy.py
```

Needs the MNIST `train.csv` from Kaggle's Digit Recognizer in `data/mnist/`, or set `DATA_DIR`.
