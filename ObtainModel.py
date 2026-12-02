from roboflow import Roboflow

rf = Roboflow(api_key="m7qzEOJG4aHGZUtdPSzm")
project = rf.workspace("catan-tiles").project("catan-tiles-7e7lr")

# Descarga el dataset (el formato "yolov11" exporta los polígonos de segmentación correctamente)
dataset = project.version(1).download("yolov11")