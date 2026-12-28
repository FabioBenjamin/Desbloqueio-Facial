
import cv2
import json
from pathlib import Path
from deepface import DeepFace

# Caminho do projeto
PastaBanco = Path(__file__).parent.parent / "banco"
CadastroArquivo = PastaBanco / "usuario.json"

PastaBanco.mkdir(parents=True, exist_ok=True)

# Detector facial do OpenCV
detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Abrir camera
camera = cv2.VideoCapture(0)

# Caso a câmera não abra, encerra automaticamente
if not camera.isOpened():
    raise SystemExit

imgCapturada = None

while True:
    correct, img = camera.read()

    if not correct:
        break

    # Espelhamento da imagem
    img = cv2.flip(img, 1)

    cv2.putText(
        img,
        "ESPACO = Cadastrar | ESC = Sair",
        (15, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65, (0, 255, 0), 2
    )

    cv2.imshow("Cadastro Facial", img)

    tecla = cv2.waitKey(1) & 0xFF

    if tecla == 32:  # ESPAÇO
        imgCapturada = img.copy()
        break

    if tecla == 27:  # ESC
        break

camera.release()
cv2.destroyAllWindows()

if imgCapturada is None:
    raise SystemExit

try:
    # Converter imagem para escala de cinza
    cinza = cv2.cvtColor(
        imgCapturada,
        cv2.COLOR_BGR2GRAY
    )

    # Detectar rostos
    rostos = detector.detectMultiScale(
        cinza,
        scaleFactor=1.1,
        minNeighbors=4,
        minSize=(40, 40)
    )

    if len(rostos) != 1:
        raise ValueError(
            f"Esperado 1 rosto, mas foram detectados {len(rostos)}."
        )

    # Recortar rosto detectado
    x, y, w, h = rostos[0]

    margem = int(w * 0.20)

    x1 = max(0, x - margem)
    y1 = max(0, y - margem)
    x2 = min(imgCapturada.shape[1], x + w + margem)
    y2 = min(imgCapturada.shape[0], y + h + margem)

    rosto = imgCapturada[y1:y2, x1:x2]

    if rosto.size == 0:
        raise ValueError("Recorte facial invalido.")

    # Gerar representação facial
    resultado = DeepFace.represent(
        img_path=rosto,
        model_name="Facenet512",
        detector_backend="skip",
        enforce_detection=False
    )

    if len(resultado) != 1:
        raise ValueError("Não foi possível gerar uma representação facial.")

    embedding = [float(x) for x in resultado[0]["embedding"]]

    cadastro = {
        "modelo": "Facenet512",
        "detector": "opencv_haar",
        "embedding": embedding
    }

    with open(CadastroArquivo, "w", encoding="utf-8") as arquivo:
        json.dump(cadastro, arquivo, indent=4)

    print("Cadastro realizado com sucesso!")
    print(f"Valores gerados: {len(embedding)}")

except Exception as erro:
    print(f"Erro ao cadastrar: {erro}")
