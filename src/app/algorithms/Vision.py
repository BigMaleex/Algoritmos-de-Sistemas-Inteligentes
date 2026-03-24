class DetectorRoboflow:
    def __init__(self, api_key, workspace, project_name, version, url_cam=0):
        # Configuración inicial
        self.rf = Roboflow(api_key=api_key)
        self.project = self.rf.workspace(workspace).project(project_name)
        self.model = self.project.version(version).model
        self.url_cam = url_cam
        self.cap = None

    def iniciar_deteccion(self):
        self.cap = cv2.VideoCapture(self.url_cam)
        print(f"Conectando a: {self.url_cam}...")

        while True:
            ret, frame = self.cap.read()
            if not ret or frame is None:
                print("Reconectando...")
                self.cap = cv2.VideoCapture(self.url_cam)
                continue

            # Inferencia
            results = self.model.predict(frame, confidence=40, overlap=30).json()

            # Dibujar resultados
            self._dibujar(frame, results)

            cv2.imshow('Deteccion en Vivo', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.detener()

    def _dibujar(self, frame, results):
        for prediction in results['predictions']:
            x, y, w, h = prediction['x'], prediction['y'], prediction['width'], prediction['height']
            start = (int(x - w / 2), int(y - h / 2))
            end = (int(x + w / 2), int(y + h / 2))
            cv2.rectangle(frame, start, end, (0, 255, 0), 2)
            cv2.putText(frame, f"{prediction['class']}", (start[0], start[1] - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    def detener(self):
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()