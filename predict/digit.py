import tensorflow as tf
import image
import numpy as np
from tensorflow.keras.preprocessing import image

def create_and_train_model():
    (train_images, train_labels), (test_images, test_labels) = tf.keras.datasets.mnist.load_data()

    train_images = train_images / 255.0
    test_images = test_images / 255.0

    model = tf.keras.Sequential([
        tf.keras.layers.Flatten(input_shape=(28, 28)),
        tf.keras.layers.Dense(512, activation='relu'),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(256, activation='relu'),
        tf.keras.layers.Dense(512, activation='relu'),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(256, activation='relu'),
        tf.keras.layers.Dense(512, activation='relu'),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(256, activation='relu'),
        tf.keras.layers.Dense(10, activation='softmax')
    ])

    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])

    model.fit(train_images, train_labels,
                        epochs=5 ,
                        validation_data=(test_images, test_labels),
                        verbose=1)
    return model

def prepare_image(img_path):
    try:
        img = image.load_img(img_path, color_mode='grayscale', target_size=(28, 28))
        img_array = image.img_to_array(img)
        img_array = 255 - img_array

        img_array = img_array / 255.0

        img_array = img_array[:, :, 0]
        img_array = np.expand_dims(img_array, axis=0)

        return img_array, True
    except Exception as e:
        print(f"Ошибка при загрузке изображения: {e}")
        return None, False

def predict_image(model, img_path):

    img_array, success = prepare_image(img_path)
    if not success:
        print("error")
        return

    predictions = model.predict(img_array, verbose = 1)
    predicted_class = np.argmax(predictions[0])
    confidence = np.max(predictions[0])

    print(f"Цифра: {predicted_class}")
    print(f"Уверенность: {confidence:.2%}")
    print("Вы великолепны")

def main():
    model = create_and_train_model()
    predict_image(model, "numb.jpg")

if __name__ == "__main__":
    main()