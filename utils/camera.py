import cv2.aruco as aruco
import cv2

# Aruco Marker Setup
markerSize=5
totalMarkers=250
key = getattr(aruco, f'DICT_{markerSize}X{markerSize}_{totalMarkers}')
arucoDict = aruco.getPredefinedDictionary(key)
parameters = aruco.DetectorParameters()
detector = aruco.ArucoDetector(arucoDict, parameters)

cap = cv2.VideoCapture(0)

async def findSlots(cameras):
    ret, frame = cap.read()
    _, ids, rejected = detector.detectMarkers(frame)
    return ids.tolist()