import numpy as np

try:
    from tensorflow import keras
except Exception:
    keras = None


def build_classification_model(input_dim):
    """Builds the classification model architecture used for cloud_cover prediction.
    Returns an uncompiled keras Model (if keras available).
    """
    if keras is None:
        raise RuntimeError("TensorFlow/Keras is not available")

    inputs = keras.layers.Input(shape=(input_dim,))
    z = keras.layers.Dense(256)(inputs)

    for _ in range(4):
        res = z
        z = keras.layers.LayerNormalization()(z)
        z = keras.layers.Dense(4 * 256)(z)
        z = keras.activations.gelu(z)
        z = keras.layers.Dense(256)(z)
        z = keras.layers.Add()([res, z])

    z = keras.layers.LayerNormalization()(z)
    z = keras.layers.Dense(9)(z)
    outputs = keras.activations.softmax(z)

    model = keras.Model(inputs=[inputs], outputs=[outputs])
    model.compile(
        loss=keras.losses.SparseCategoricalCrossentropy(),
        optimizer=keras.optimizers.Adam(),
        metrics=[keras.metrics.SparseCategoricalAccuracy()],
    )
    return model


def build_regression_model(n_features):
    """Builds the regression model architecture used for MWH prediction.
    Returns a compiled keras Model.
    """
    if keras is None:
        raise RuntimeError("TensorFlow/Keras is not available")

    inputs = keras.layers.Input(shape=(n_features,))
    z = keras.layers.Dense(128)(inputs)

    for _ in range(2):
        res = z
        z = keras.layers.LayerNormalization()(z)
        z = keras.layers.Dense(2 * 128)(z)
        z = keras.activations.gelu(z)
        z = keras.layers.Dense(128)(z)
        z = keras.layers.Add()([res, z])

    z = keras.layers.LayerNormalization()(z)
    z = keras.layers.Dense(1)(z)
    outputs = keras.activations.linear(z)

    model = keras.Model(inputs, outputs)
    model.compile(
        optimizer=keras.optimizers.Adam(),
        loss=keras.losses.MeanSquaredError(),
        metrics=[keras.metrics.MeanSquaredError(), keras.metrics.MeanAbsolutePercentageError()],
    )
    return model
