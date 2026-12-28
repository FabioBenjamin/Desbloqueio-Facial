import cv2
import json
import numpy as np

from pathlib import Path
from deepface import DeepFace
from threading import Lock


# Caminho do projeto
PastaProjeto = Path(__file__).resolve().parent.parent
PastaBanco = PastaProjeto / "banco"
CadastroArquivo = PastaBanco / "usuario.json"

# Configuracoes
LIMIAR = 0.30
MODELO = "Facenet512"

# Controle do sistema
Executando = True
Bloqueio = Lock()


# Carregar cadastro facial
def carregarCadastro():

    print("Procurando cadastro em:")
    print(CadastroArquivo)

    if not CadastroArquivo.exists():
        raise FileNotFoundError(
            f"Cadastro facial nao encontrado: {CadastroArquivo}"
        )

    with open(CadastroArquivo, "r", encoding="utf-8") as arquivo:
        cadastro = json.load(arquivo)

    if cadastro.get("modelo") != MODELO:
        raise ValueError("Modelo facial incompatível.")

    embedding = np.array(
        cadastro["embedding"],
        dtype=np.float32
    )

    if embedding.shape != (512,):
        raise ValueError("Embedding cadastrado invalido.")

    return embedding


# Detector facial do OpenCV
def carregarDetector():

    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    if detector.empty():
        raise RuntimeError("Erro ao carregar detector facial.")

    return detector


# Detectar e recortar rosto
def detectarRosto(imagem, detector):

    cinza = cv2.cvtColor(
        imagem,
        cv2.COLOR_BGR2GRAY
    )

    rostos = detector.detectMultiScale(
        cinza,
        scaleFactor=1.1,
        minNeighbors=4,
        minSize=(40, 40)
    )

    if len(rostos) != 1:
        raise ValueError(
            "Necessario detectar exatamente um rosto."
        )

    x, y, w, h = rostos[0]

    margem = int(w * 0.20)

    x1 = max(0, x - margem)
    y1 = max(0, y - margem)
    x2 = min(imagem.shape[1], x + w + margem)
    y2 = min(imagem.shape[0], y + h + margem)

    rosto = imagem[y1:y2, x1:x2]

    if rosto.size == 0:
        raise ValueError("Recorte facial invalido.")

    return rosto


# Gerar representacao facial
def gerarEmbedding(rosto):

    resultado = DeepFace.represent(
        img_path=rosto,
        model_name=MODELO,
        detector_backend="skip",
        enforce_detection=False
    )

    if len(resultado) != 1:
        raise ValueError("Representacao facial invalida.")

    embedding = np.array(
        resultado[0]["embedding"],
        dtype=np.float32
    )

    if embedding.shape != (512,):
        raise ValueError("Embedding invalido.")

    if not np.all(np.isfinite(embedding)):
        raise ValueError("Embedding contem valores invalidos.")

    return embedding


# Calcular distancia facial
def calcularDistancia(embedding1, embedding2):

    denominador = (
        np.linalg.norm(embedding1) *
        np.linalg.norm(embedding2)
    )

    if denominador == 0:
        raise ValueError("Embedding invalido.")

    similaridade = np.dot(
        embedding1,
        embedding2
    ) / denominador

    return float(1.0 - similaridade)


# Realizar verificacao facial
def verificarIdentidade(imagem, embeddingCadastrado, detector):

    rosto = detectarRosto(
        imagem,
        detector
    )

    embeddingAtual = gerarEmbedding(rosto)

    distancia = calcularDistancia(
        embeddingCadastrado,
        embeddingAtual
    )

    return {
        "distancia": distancia,
        "correspondencia_experimental": distancia < LIMIAR
    }


# Executar motor facial
def executar():

    global Executando

    print("====================================")
    print("       FACIAL ENGINE PYTHON")
    print("====================================")

    embeddingCadastrado = carregarCadastro()
    detector = carregarDetector()

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        raise RuntimeError("Erro ao abrir webcam.")

    print("Camera iniciada.")
    print("ESPACO = Realizar teste")
    print("ESC = Encerrar")

    try:

        while Executando:

            correct, imagem = camera.read()

            if not correct:
                print("Erro na captura da webcam.")
                break

            imagem = cv2.flip(imagem, 1)

            cv2.putText(
                imagem,
                "ESPACO = TESTAR | ESC = SAIR",
                (15, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (0, 255, 0),
                2
            )

            cv2.imshow(
                "Facial Engine",
                imagem
            )

            tecla = cv2.waitKey(1) & 0xFF

            if tecla == 27:
                break

            if tecla == 32:

                try:

                    resultado = verificarIdentidade(
                        imagem.copy(),
                        embeddingCadastrado,
                        detector
                    )

                    distancia = resultado["distancia"]

                    print(
                        f"Distancia facial: {distancia:.4f}"
                    )

                    if resultado["correspondencia_experimental"]:
                        print("CORRESPONDENCIA EXPERIMENTAL.")
                    else:
                        print("SEM CORRESPONDENCIA.")

                    print("------------------------------------")

                except Exception as erro:
                    print("Erro na verificacao:", erro)

    finally:

        Executando = False

        camera.release()
        cv2.destroyAllWindows()

        print("Facial Engine encerrado.")


# Inicializar sistema
if __name__ == "__main__":

    try:
        executar()

    except Exception as erro:
        print("Erro no sistema:", erro)
