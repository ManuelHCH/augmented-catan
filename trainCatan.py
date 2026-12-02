from ultralytics import YOLO
import cv2

if __name__ == "__main__":
    Mode = input("Enter 'train' to train the model or 'test' to test the model: ")
    if Mode.lower() == 'test':
        model = YOLO("runs/segment/train4/weights/best.pt")
        results = model.predict(source="tablero_catan2.jpeg", conf=0.5)
        boxes = results[0].boxes.xyxy.cpu().numpy()
        print(boxes)
        for result in results:
            # Dibujar cajas y máscaras de segmentación
            img_segmentada = result.plot(boxes=False)
            cv2.imshow("Catan Segmentation", img_segmentada)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
    elif Mode.lower() == 'train':

        # Cargar el modelo de segmentación
        model = YOLO("yolo11s-seg.pt")

        # Entrenar apuntando a la ruta exacta del data.yaml descargado
        model.train(
            data="Catan-Tiles-1/data.yaml",
            epochs=60,
            imgsz=640,
            device=0
        )