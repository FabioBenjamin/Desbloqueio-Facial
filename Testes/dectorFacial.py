import cv2

# Detector facial através do OpenCV
detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Abrir camera
camera = cv2.VideoCapture(0)

# Caso a camera nao abra, ela sai automaticamente
if not camera.isOpened():
    exit()

while True:

    correct, img = camera.read()

    # Caso não de certo a variavel "correct" travar programa
    if not correct:
        break

    # Espelhamento da imagem
    img = cv2.flip(img, 1)

    # Converter para escala de cinza
    cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detector facial
    cara = detector.detectMultiScale(
        cinza,
        scaleFactor = 1.2,
        minNeighbors = 5,
        minSize = (60,60)
    )

    # Forma retangular verde no rosto
    for (x, y, largura, altura) in cara:

        cv2.rectangle(
            img, (x,y),
            (x + largura, y + altura), # Tamanho do retangulo
            (0, 255, 0), 2
        )

        cv2.putText(
            img, "",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7, (0, 255, 0), 2
        )

        # Quantidade de rostos detectados
        cv2.putText(
            img,
            f"rostos: {len(cara)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1, (255, 255, 255), 2
        )

    cv2.imshow("", img)

    # Faz a tecla "ESC" finalizar o programa
    if cv2.waitKey(1) == 27:
        break

# Libera a camera
camera.release()
cv2.destroyWindow()