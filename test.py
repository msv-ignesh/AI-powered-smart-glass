from gtts import gTTS
import pygame
import time

pygame.mixer.init()

tts = gTTS("Audio test successful", lang="en")
tts.save("test.mp3")

pygame.mixer.music.load("test.mp3")
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    time.sleep(0.1)
