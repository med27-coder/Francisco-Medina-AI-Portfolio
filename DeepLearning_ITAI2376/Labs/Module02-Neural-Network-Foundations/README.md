# Module 02 — Neural Network Foundations: From Scratch to Frameworks

## What I Did

Built a complete neural network from the ground up in NumPy — forward pass, loss computation, and backpropagation with manual weight updates — before rebuilding the same network in both PyTorch and TensorFlow to understand what each framework abstracts away.

## What I Learned

- How the chain rule drives every weight update through backpropagation
- PyTorch's imperative style vs TensorFlow/Keras's declarative pipeline
- Every `loss.backward()` call became meaningful after writing it by hand

## Challenges

Getting the matrix dimensions right during manual backpropagation required careful attention to transpose operations. The moment everything lined up and the loss started decreasing was a genuine insight.

## Technologies Used

Python · NumPy · PyTorch (`nn.Module`, `DataLoader`) · TensorFlow/Keras · Matplotlib · Google Colab

## How to Run

Open `Module_02_Lab_Francisco_Medina_ITAI2376.ipynb` in [Google Colab](https://colab.research.google.com/) and run all cells in order.
