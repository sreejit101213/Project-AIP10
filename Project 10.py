import cv2
import numpy as np

# ----------------------------
# Global Variables
# ----------------------------
image = None

# Default parameters
canny_threshold1 = 100
canny_threshold2 = 200
gaussian_kernel = 5
median_kernel = 5
sobel_kernel = 3
laplacian_kernel = 3

current_filter = "None"
current_edge = "Canny"


# ----------------------------
# Trackbar Callback
# ----------------------------
def nothing(x):
    pass


# ----------------------------
# Load Image
# ----------------------------
def load_image(path):
    global image

    img = cv2.imread(path)

    if img is None:
        print("Error loading image")
        exit()

    image = cv2.resize(img, (700, 500))


# ----------------------------
# Apply Filter
# ----------------------------
def apply_filter(img):
    result = img.copy()

    if current_filter == "Gaussian":
        k = gaussian_kernel
        if k % 2 == 0:
            k += 1
        result = cv2.GaussianBlur(result, (k, k), 0)

    elif current_filter == "Median":
        k = median_kernel
        if k % 2 == 0:
            k += 1
        result = cv2.medianBlur(result, k)

    return result


# ----------------------------
# Edge Detection
# ----------------------------
def apply_edge_detection(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    if current_edge == "Canny":
        edges = cv2.Canny(gray, canny_threshold1, canny_threshold2)

    elif current_edge == "Sobel":
        k = sobel_kernel
        if k % 2 == 0:
            k += 1

        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=k)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=k)

        edges = cv2.magnitude(sobelx, sobely)
        edges = np.uint8(np.absolute(edges))

    elif current_edge == "Laplacian":
        k = laplacian_kernel
        if k % 2 == 0:
            k += 1

        lap = cv2.Laplacian(gray, cv2.CV_64F, ksize=k)
        edges = np.uint8(np.absolute(lap))

    else:
        edges = gray

    return edges


# ----------------------------
# Main Function
# ----------------------------
def main():
    global canny_threshold1
    global canny_threshold2
    global gaussian_kernel
    global median_kernel
    global sobel_kernel
    global laplacian_kernel
    global current_filter
    global current_edge

    # Image path
    image_path = "ai-churns-out-funnier.jpg"

    load_image(image_path)

    cv2.namedWindow("Controls")
    cv2.resizeWindow("Controls", 500, 300)

    # Trackbars
    cv2.createTrackbar("Canny Thresh1", "Controls", 100, 500, nothing)
    cv2.createTrackbar("Canny Thresh2", "Controls", 200, 500, nothing)

    cv2.createTrackbar("Gaussian Kernel", "Controls", 5, 31, nothing)
    cv2.createTrackbar("Median Kernel", "Controls", 5, 31, nothing)

    cv2.createTrackbar("Sobel Kernel", "Controls", 3, 31, nothing)
    cv2.createTrackbar("Laplacian Kernel", "Controls", 3, 31, nothing)

    print("\nControls")
    print("----------------")
    print("1 -> Canny")
    print("2 -> Sobel")
    print("3 -> Laplacian")
    print("g -> Gaussian Filter")
    print("m -> Median Filter")
    print("n -> No Filter")
    print("q -> Quit")

    while True:

        # Get trackbar values
        canny_threshold1 = cv2.getTrackbarPos(
            "Canny Thresh1", "Controls"
        )
        canny_threshold2 = cv2.getTrackbarPos(
            "Canny Thresh2", "Controls"
        )

        gaussian_kernel = cv2.getTrackbarPos(
            "Gaussian Kernel", "Controls"
        )
        median_kernel = cv2.getTrackbarPos(
            "Median Kernel", "Controls"
        )

        sobel_kernel = cv2.getTrackbarPos(
            "Sobel Kernel", "Controls"
        )
        laplacian_kernel = cv2.getTrackbarPos(
            "Laplacian Kernel", "Controls"
        )

        # Apply filter
        filtered = apply_filter(image)

        # Apply edge detection
        processed = apply_edge_detection(filtered)

        # Display
        cv2.imshow("Original Image", image)
        cv2.imshow("Processed Image", processed)

        key = cv2.waitKey(1) & 0xFF

        # Edge methods
        if key == ord('1'):
            current_edge = "Canny"

        elif key == ord('2'):
            current_edge = "Sobel"

        elif key == ord('3'):
            current_edge = "Laplacian"

        # Filters
        elif key == ord('g'):
            current_filter = "Gaussian"

        elif key == ord('m'):
            current_filter = "Median"

        elif key == ord('n'):
            current_filter = "None"

        # Quit
        elif key == ord('q'):
            break

    cv2.destroyAllWindows()


# ----------------------------
# Run
# ----------------------------
if __name__ == "__main__":
    main()