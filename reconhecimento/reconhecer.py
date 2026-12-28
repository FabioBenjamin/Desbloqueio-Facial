import cv2
import json
import numpy as np
from pathlib import Path
from deepface import DeepFace

# Caminho do projeto
PastaBanco = Path(__file__).parent.parent
CadastroArquivo = PastaBanco / "banco" / "usuario.json"

# Verificar cadastro
if not CadastroArquivo.exists():
    raise SystemExit

with open(CadastroArquivo, "r") as arquivo:
    cadastro = json.load(arquivo)

seqVetor_Cadastro = np.array(
    cadastro["embedding"],
    dtype = np.float32
)

# Calculo da distancia de cosseno
def calcularDistancia(vetor1, vetor2):
    denominador = (np.linalg.norm(vetor1) * np.linalg.norm(vetor2))

    # Caso o valor for 0 da erro
    if denominador == 0:
        raise ValueError

    similar = np.dot(vetor1, vetor2) / denominador
    return 1.0 - similar

# Abrir camera
camera = cv2.VideoCapture(0)

# Caso a câmera não abra, encerra automaticamente
if not camera.isOpened():
    raise SystemExit

while True:
    correct, img = camera.read()

    # Caso não de certo a variavel "correct" travar programa
    if not correct:
        break

    # Espelhamento da imagem
    img = cv2.flip(img, 1)

    cv2.putText(
        img,
        "ESPACO = Reconhecer | ESC = Sair",
        (15, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2
    )

    cv2.imshow("Reconhecimento Facial", img)

    tecla = cv2.waitKey(1) & 0xFF

    if tecla == 27:
        break

    if tecla == 32:

        try:
            result = DeepFace.represent(
                img_path = img.copy(),
                model_name = "Facenet512",
                detector_backend = "opencv",
                enforce_detection = True
            )

            # Caso o "result" seja diferente de 1, continua o programa
            if len(result) != 1:
                continue

            seqVetor_Atual = np.array(
                result[0]["embedding"],
                dtype = np.float32
            )

            distancia = calcularDistancia(seqVetor_Cadastro, seqVetor_Atual)
            print(f"Distancia facial: {distancia:.4f}")

            # Limiar experimental, precisa ser calibrado
            limiar = 0.30

            if distancia < limiar:
                print("Correspondencia facial reconhecida")
            else:
                print("Rosto não encontrado no banco")

        except Exception as erro:
            print("Erro: ", erro)

camera.release()
cv2.destroyWindow()