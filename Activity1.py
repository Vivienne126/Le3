import cv2
import mediapipe as mp
import numpy as np
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from comtypes import CLSCTX_ALL
from math import hypot
import screen_brightness_control as sbc

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

try:
    devices=AudioUtilities.GetSpeakers()
    interface=devices.Activate(IAudioEndpointVolume._iid_,CLSCTX_ALL,None)
    volume=interface.QueryInterface(IAudioEndpointVolume)
    volumerange=volume.GetVolumeRange()
    minvolume=volumerange[0]
    maxvolume=volumerange[1]
except Exception as e:
    print("Error initialising pycaw")
    exit()

cap=cv2.VideoCapture(0)
if not cap.isOpened():
    print("Could not open webcam")
    exit()

while True:
    succes,ing=cap.read()
    if not succes:
        print("Failed to read frame from web cam")
    ing=cv2.flip(ing,1)
    ingrgb=cv2.cvtColor(ing , cv2.COLOR_BGR2RGB)
    results=hands.process(ingrgb)
    if results.multi_hand_landmarks and results.multi_handedness:
        for i , hand_landmarks in enumerate(results.multi_hand_landmarks):
            handlabel=results.multi_handedness[i].classification[0].label

    

    
