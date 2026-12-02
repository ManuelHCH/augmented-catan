import cv2 as cv
import argparse
import numpy as np

# Gestión de parámetros
parser = argparse.ArgumentParser(description = 'Programa para cargar y mostrar una imagen')
parser.add_argument('--entrada', '-e', type=str, default='Mapa4.jpeg')
parser.add_argument('--maderas', '-m', type=str, default='Maderas.jpeg')
parser.add_argument('--rocas', '-r', type=str, default='Rocas.jpeg')
parser.add_argument('--ovejas', '-o', type=str, default='Ovejas.jpeg')
parser.add_argument('--ladrillos', '-l', type=str, default='Ladrillos.jpeg')
parser.add_argument('--pajas', '-p', type=str, default='Pajas.jpeg')
parser.add_argument('--desierto', '-d', type=str, default='Desierto.jpeg') 
args = parser.parse_args()

# Cargamos la imagen indicada
img = cv.imread(args.entrada, cv.IMREAD_COLOR)
img = cv.resize(img, (1000, 800), interpolation=cv.INTER_CUBIC)
# Comprobamos que la imagen se ha podido leer
if img is None:
    print("Error al cargar la imagen", args.entrada)
    quit()

dst = cv.pyrMeanShiftFiltering(img, 15, 80)
cv.imshow('Contornos', dst)
cv.waitKey(0)
edges = cv.Canny(dst, 50, 50, 50)
cv.imshow('Bordes', edges)

# Ejecutamos Hough
lines = cv.HoughLinesP(edges, 1, np.pi/180, 20, None, 10, 0)

# Dibujamos las líneas resultantes sobre una copia de la imagen original
dst = img.copy()
if lines is not None:
    for l in range(len(lines)):
        line = lines[l][0]
        cv.line(dst, (line[0], line[1]), (line[2], line[3]), (0, 0, 255), 2, cv.LINE_AA)

cv.imshow('Lineas', dst)
cv.waitKey(q)
cv.destroyAllWindows()
