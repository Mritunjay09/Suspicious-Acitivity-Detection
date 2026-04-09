def main():
    # Import packages
    import numpy as np
    import os
    import gc   # Garbage collector for cleaning deleted data from memory
    from PIL import Image
    from tqdm import tqdm

    img_cols, img_rows = 64, 64

    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

    # ---- Abnormal/Suspicious event images ----
    Fall_dir = os.path.join(SCRIPT_DIR, "dataset", "suspicious")

    vid_dir = []
    if os.path.exists(Fall_dir):
        for root_d, dirs, files in os.walk(Fall_dir):
            for i in range(len(files)):
                vid_dir.append(root_d + '/' + files[i])
    else:
        print(f"WARNING: Training data directory not found: {Fall_dir}")
        print("Please create 'src/dataset/suspicious/' and 'src/dataset/normal/' with training images.")
        return "Error: Training data not found"

    immatrix = np.array([np.array(Image.open(im2).convert('L').resize((img_cols, img_rows))).flatten()
                  for im2 in tqdm(vid_dir, desc="Loading suspicious images")], 'f')

    ###### Normal event images
    del vid_dir
    gc.collect()

    NotFall_dir = os.path.join(SCRIPT_DIR, "dataset", "normal")

    vid_dir = []
    if os.path.exists(NotFall_dir):
        for root_d, dirs, files in os.walk(NotFall_dir):
            for i in range(len(files)):
                vid_dir.append(root_d + '/' + files[i])
    else:
        print(f"WARNING: Training data directory not found: {NotFall_dir}")
        return "Error: Training data not found"

    immatrix2 = np.array([np.array(Image.open(im2).convert('L').resize((img_cols, img_rows))).flatten()
                  for im2 in tqdm(vid_dir, desc="Loading normal images")], 'f')

    del vid_dir
    gc.collect()

    ####################################################################################################################

    Mainmatrix = np.vstack((immatrix, immatrix2))

    num_samples = Mainmatrix.shape[0]
    num_suspicious = immatrix.shape[0]

    label = np.ones((num_samples,), dtype=int)

    label[0:num_suspicious] = 1
    label[num_suspicious:] = 0

    from sklearn.model_selection import train_test_split
    from sklearn.utils import shuffle
    from keras.utils import to_categorical

    data, Label = shuffle(Mainmatrix, label, random_state=2)
    train_data = [data, Label]

    nb_classes = 2

    (X, y) = (train_data[0], train_data[1])

    # STEP 1: split X and y into training and testing sets
    X_train, X_test, Y_train, Y_test = train_test_split(X, y, test_size=0.3, random_state=1)

    X_train = X_train.reshape(X_train.shape[0], img_cols, img_rows, 1)
    X_test = X_test.reshape(X_test.shape[0], img_cols, img_rows, 1)

    X_train = X_train.astype('float32')
    X_test = X_test.astype('float32')

    X_train /= 255
    X_test /= 255

    print('y_train shape:', Y_train.shape)
    print('X_train shape:', X_train.shape)
    print(X_train.shape[0], 'train samples')
    print(X_test.shape[0], 'test samples')

    # convert class vectors to binary class matrices
    Y_train = to_categorical(Y_train, nb_classes)
    Y_test = to_categorical(Y_test, nb_classes)


    #######################################################################################################
    from keras.models import Sequential
    from keras.layers import Dense, Conv2D, Flatten

    MODEL_NAME = os.path.join(SCRIPT_DIR, "abnormalevent.h5")

    #####################CNN basic MODEL#############################################
    model = Sequential()

    model.add(Conv2D(64, kernel_size=3, activation='relu', input_shape=(img_cols, img_rows, 1)))

    model.add(Conv2D(32, kernel_size=3, activation='relu'))

    model.add(Flatten())

    model.add(Dense(2, activation='softmax'))


    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

    model.fit(X_train, Y_train, validation_data=(X_test, Y_test), epochs=10)

    model.save(MODEL_NAME)

    predictions = model.predict(X_train)

    ##################################################################################

    accuracy = 0
    for prediction, actual in zip(predictions, Y_train):
        predicted_class = np.argmax(prediction)
        actual_class = np.argmax(actual)
        if(predicted_class == actual_class):
            accuracy += 1

    accuracy = (accuracy / len(Y_train)) * 100

    A = "Training Accuracy is {0}".format(accuracy)

    return A


if __name__ == "__main__":
    result = main()
    print(result)
