#
#   This script converts a Keras model to TensorFlow Lite format.
#
import os
import tensorflow as tf


def convert_model(model_path, output_path):
    print(f"Cargando modelo desde: {model_path}")

    try:
        # Cargar el modelo
        model = tf.keras.models.load_model(model_path)

    except Exception as e:
        print(f"Error al cargar el modelo: {str(e)}")
        return

    # Configurar el conversor
    converter = tf.lite.TFLiteConverter.from_keras_model(model)

    # Habilitar operadores de TensorFlow
    converter.target_spec.supported_ops = [
        tf.lite.OpsSet.TFLITE_BUILTINS,  # Operadores estándar de TFLite
        tf.lite.OpsSet.SELECT_TF_OPS  # Operadores de TensorFlow adicionales
    ]

    # Deshabilitar la conversión de operaciones de lista de tensores
    converter._experimental_lower_tensor_list_ops = False

    # Opcional: aplicar optimizaciones
    converter.optimizations = [tf.lite.Optimize.DEFAULT]

    # Convertir el modelo
    print("Convirtiendo el modelo...")
    try:
        tflite_model = converter.convert()

        # Guardar el modelo convertido
        with open(output_path, 'wb') as f:
            f.write(tflite_model)

        print(f"¡Modelo convertido y guardado en {output_path}!")

        # Verificar el tamaño del modelo
        size_kb = os.path.getsize(output_path) / 1024
        print(f"Tamaño del modelo: {size_kb:.2f} KB")

    except Exception as e:
        print(f"Error durante la conversión: {str(e)}")


if __name__ == '__main__':
    model_path = '../model/model_example.h5'
    output_path = '../model/model_converted.tflite'
    convert_model(model_path, output_path)
