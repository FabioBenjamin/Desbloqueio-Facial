import cv2

# inicialização da webcam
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

    # Exibir
    cv2.imshow("", img)

    # Faz a tecla "ESC" finalizar o programa
    if cv2.waitKey(1) == 27:
        break

# Libera a camera
camera.release()
cv2.destroyWindow()