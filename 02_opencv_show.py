import cv2
img = cv2.imread('image.jpg')
if img is None:
    print('Place an image named image.jpg in the script folder')
else:
    cv2.imshow('img', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()