import cv2

img = cv2.imread('background.jpg')  #image read

#cv2.imshow('imgage',img)  # window initialisation for image show
#cv2.waitKey(0)   #image frame wait  time in ms  and 0 pass keyword any key press
#cv2.destroyAllWindows()# all windows close
# cv2.destroyWindow()   # only one window close
cv2.imshow("wscube tech",img)
cv2.imshow("wscube tech 1",img)
cv2.waitKey(0)
