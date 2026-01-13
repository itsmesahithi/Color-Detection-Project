import cv2
import pandas as pd

# Load dataset
csv = pd.read_csv("colors.csv")

# List of images
images = ["image1.jpg", "image2.jpg", "image3.jpg"]  # Add your image file names here

# Variables
clicked = False
r = g = b = xpos = ypos = 0

# Function to get color name
def get_color_name(R, G, B):
    minimum = 10000
    cname = ""
    for i in range(len(csv)):
        d = abs(R - csv.loc[i, "R"]) + abs(G - csv.loc[i, "G"]) + abs(B - csv.loc[i, "B"])
        if d <= minimum:
            minimum = d
            cname = csv.loc[i, "color_name"]
    return cname

# Mouse click function
def draw_function(event, x, y, flags, param):
    global b, g, r, xpos, ypos, clicked
    if event == cv2.EVENT_LBUTTONDOWN:
        clicked = True
        xpos = x
        ypos = y
        b, g, r = param[y, x]
        b = int(b)
        g = int(g)
        r = int(r)

# Loop through images
for img_file in images:
    img = cv2.imread(img_file)
    if img is None:
        print(f"ERROR: {img_file} not found!")
        continue  # Skip to next image if not found

    cv2.namedWindow("Color Detection")
    cv2.setMouseCallback("Color Detection", draw_function, img)

    while True:
        cv2.imshow("Color Detection", img)
        if clicked:
            cv2.rectangle(img, (20, 20), (750, 60), (b, g, r), -1)
            text = get_color_name(r, g, b) + f" R={r} G={g} B={b}"
            cv2.putText(img, text, (50, 50), 2, 0.8, (255,255,255), 2)
            clicked = False

        if cv2.waitKey(20) & 0xFF == 27:  # Press ESC to close current image
            break

cv2.destroyAllWindows()
