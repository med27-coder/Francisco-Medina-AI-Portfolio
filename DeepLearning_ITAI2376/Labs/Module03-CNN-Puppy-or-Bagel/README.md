# Module 03 — CNN Image Classifier: Puppy or Bagel?

## What I Did

Built a Convolutional Neural Network from scratch using TensorFlow/Keras to classify images as puppies or bagels — one of the internet's most visually tricky challenges. Applied data augmentation, dropout regularization, and early stopping to produce a generalizing model.

## What I Learned

- CNNs learn spatial features (fur texture, round shapes, sesame seeds) that flat networks are blind to
- Convolutional layers preserve spatial structure; pooling compresses it; dropout prevents memorization
- Plotting training vs. validation curves reveals overfitting before it becomes a problem

## Challenges

Finding the right balance between model depth and overfitting on a small dataset required several architecture iterations. Adding augmentation (horizontal flip, rotation) was the turning point.

## Technologies Used

Python · TensorFlow/Keras (`Conv2D`, `MaxPooling2D`, `Dense`, `Dropout`) · Matplotlib · Google Colab

## How to Run

Open `Module_03_Lab_Francisco_Medina_ITAI2376.ipynb` in [Google Colab](https://colab.research.google.com/) and run all cells in order.
