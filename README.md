
# 🔐 Facial Authentication

Sistema experimental de reconhecimento facial desenvolvido em **Python e C++**, utilizando webcam para identificação facial e preparando uma futura integração com os mecanismos de autenticação do Windows 11.

---

## 🎯 Objetivo do Projeto

Desenvolver um sistema próprio de reconhecimento facial, com o objetivo de estudar visão computacional, inteligência artificial, programação nativa e segurança de autenticação.

O projeto pretende:

- Capturar imagens utilizando uma webcam.
- Detectar rostos com OpenCV.
- Gerar representações faciais utilizando DeepFace.
- Comparar representações faciais para verificar correspondências.
- Desenvolver um núcleo nativo utilizando C++.
- Implementar comunicação entre Python e C++.
- Preparar uma arquitetura para futura integração com o Windows Hello.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Motor de reconhecimento facial |
| OpenCV | Captura e detecção facial |
| DeepFace | Reconhecimento facial |
| FaceNet512 | Geração de embeddings |
| NumPy | Operações matemáticas |
| C++17 | Desenvolvimento do núcleo nativo |
| Visual Studio Code | Ambiente de desenvolvimento |
| MSYS2 / MinGW-w64 | Compilador C++ |
| Windows 11 Pro | Sistema operacional |

---

## 📁 Estrutura do Projeto

```text
Facial/
│
├── banco/
│   └── usuario.json
│
├── interface/
│   └── main.py
│
├── autenticacao/
│   │
│   ├── python/
│   │   └── main.py
│   │
│   └── cpp/
│       └── main.cpp
│
├── .venv/
│
└── README.md
```

---

## 🐍 Configuração do Ambiente Python

O projeto utiliza Python 3.12 em um ambiente virtual independente.

### 1. Criar o ambiente virtual

```powershell
py -3.12 -m venv .venv
```

### 2. Ativar o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Atualizar o pip

```powershell
python -m pip install --upgrade pip
```

### 4. Instalar as dependências

```powershell
python -m pip install opencv-python numpy pillow deepface
```

### 5. Verificar as instalações

```powershell
python -c "import cv2, numpy; from deepface import DeepFace; print('Ambiente funcionando!')"
```

---

## 👤 Motor de Reconhecimento Facial

O motor facial é desenvolvido em Python e utiliza OpenCV e DeepFace.

### Funcionalidades implementadas

- Captura de imagens pela webcam.
- Detecção facial utilizando Haar Cascade.
- Recorte da região facial.
- Geração de embeddings com FaceNet512.
- Comparação utilizando distância por similaridade de cosseno.
- Verificação experimental de correspondência facial.

### Configurações atuais

```python
LIMIAR = 0.30
MODELO = "Facenet512"
```

O modelo FaceNet512 gera uma representação facial de 512 dimensões.

O limiar configurado é experimental e ainda precisa ser validado com testes de identificação e rejeição.

### Executar o motor facial

```powershell
python autenticacao/python/main.py
```

### Controles

| Tecla | Função |
|---|---|
| ESPAÇO | Realizar teste facial |
| ESC | Encerrar o sistema |

---

## ⚙️ Desenvolvimento C++

O projeto utiliza C++17 para desenvolver o núcleo nativo responsável pelas futuras operações de integração e autenticação.

### Compilador

O ambiente planejado utiliza MSYS2 com MinGW-w64 UCRT64.

Diretório esperado:

```text
C:\msys64\ucrt64\bin
```

Verificar instalação:

```powershell
g++ --version
```

### Compilar o projeto

```powershell
cd C:\Facial\autenticacao\cpp

g++ -std=c++17 main.cpp -o FacialCore.exe
```

### Executar

```powershell
.\FacialCore.exe
```

---

## 🔗 Arquitetura Planejada

A arquitetura prevê a comunicação entre os módulos Python e C++.

```text
           WEBCAM
             |
             v
       FACIAL ENGINE   
          PYTHON       
             |
             v
      RECONHECIMENTO   
        DE ROSTO       
             |
             v
       COMUNICAÇÃO     
       LOCAL SEGURA     
             |
             v
        FACIAL CORE    
            C++         
             |
             v
      CAMADA SEGURA DE  
       AUTENTICAÇÃO    
             |
             v
    FUTURA INTEGRAÇÃO 
       COM WINDOWS     
   
```

A comunicação deverá utilizar validação de mensagens, autenticação criptográfica e proteção contra repetição de solicitações.

---

## 🔐 Segurança

O reconhecimento facial atual é experimental e não deve ser utilizado isoladamente como mecanismo de desbloqueio do Windows.

Antes de qualquer integração real, serão necessários:

- Detecção de vivacidade facial (Liveness Detection).
- Proteção contra fotografias e vídeos apresentados à câmera.
- Proteção dos dados biométricos armazenados.
- Comunicação autenticada entre os módulos.
- Validação criptográfica das solicitações.
- Proteção contra ataques de repetição.
- Mecanismo seguro de recuperação de acesso.

A integração futura deverá respeitar os mecanismos oficiais de autenticação do Windows, sem contornar o Windows Hello ou substituir os controles de segurança do sistema operacional.

---

## 🚧 Roadmap

### Python e reconhecimento facial

- [x] Configuração do Python.
- [x] Criação do ambiente virtual.
- [x] Instalação do OpenCV.
- [x] Instalação do DeepFace.
- [x] Configuração do modelo FaceNet512.
- [x] Cadastro facial.
- [x] Geração de embedding de 512 dimensões.
- [x] Implementação da comparação facial.
- [x] Captura pela webcam.
- [x] Reconhecimento facial experimental.
- [x] Correção do caminho do cadastro facial.

### Desenvolvimento C++

- [ ] Instalação do compilador GCC.
- [ ] Configuração do C++ no VS Code.
- [ ] Criação do FacialCore.
- [ ] Implementação do núcleo nativo.
- [ ] Comunicação entre Python e C++.

### Segurança e autenticação

- [ ] Implementação de Liveness Detection.
- [ ] Proteção dos dados biométricos.
- [ ] Comunicação criptograficamente autenticada.
- [ ] Proteção contra repetição de mensagens.
- [ ] Implementação da camada segura de autenticação.
- [ ] Pesquisa de integração oficial com Windows Hello.

---

## 📌 Estado Atual do Projeto

**Status:** Em desenvolvimento.

O motor facial em Python está funcionando.

Atualmente, o sistema consegue:

- Abrir a webcam.
- Detectar o rosto.
- Gerar representações faciais.
- Comparar o rosto capturado com o cadastro.
- Identificar correspondências experimentais.

A implementação do núcleo C++ e a comunicação entre os módulos estão nas próximas etapas.

---

## 👨‍💻 Desenvolvimento

Projeto experimental desenvolvido para fins de estudo e aprendizado nas áreas de:

- Inteligência Artificial.
- Visão Computacional.
- Reconhecimento Facial.
- Python.
- C++.
- Segurança da Informação.
- Sistemas de Autenticação Windows.

---

**Facial Authentication — Desenvolvimento em andamento.**
