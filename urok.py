impor tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np
import matplotlib.pyplot as plt

(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

x_train = x_train.reshape(-1, 28, 28, 1).astype("float32")
x_test = x_test.reshape(-1, 28, 28, 1).astype("float32")


print("Форма данных после подготовки:", x_train.shape)

model = models.Sequential([
        layers.Conv2D(32, (3, 3), activation="relu", input_shape=(28, 28, 1)),
        layers.MaxPooling2D((2, 2)),

        layers.Conv2D(64, (3, 3), activation="relu"),
        layers.MaxPooling2D((2, 2)),

        layers.Conv2D(64, (3, 3), activation="relu"),
        layers.Flatten(),

        layers.Dense(64, activation="relu"),
        layers.Dense(10, activation="softmax")
])


model.summary()

model.compile(
    optimizer = "adam",
    loss = "sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

history = model.fit(
    x_train, y_train,
    epochs=5,
    batch_size=64,
    validation_split=0.1
    verbose=1
)

test_loss, test_acc = model.evaluate(x_test, y_test, verbose=0)
print(f"Точность тестовых данных: {test_acc * 100:.2f}%")

predictions = model.predict(x_test[:5])

print("\nПримеры предсказаний: ")
for i in range(5):
    predict_digit = np.argmax(predictions[i])
    true_digit = y_test[i]
    confidence = predictions[i][predict_digit] * 100
    print(f"Изображение {i+1}: предсказано {predict_digit}",
          f"настоящая цифра {true_digit}, уверенность {confidence:.1f}%")