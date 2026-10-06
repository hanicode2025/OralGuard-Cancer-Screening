import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog
import os


def check_quality(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    blur = cv2.Laplacian(gray, cv2.CV_64F).var()
    brightness = gray.mean()
    contrast = gray.std()

    issues = []

    if blur < 100:
        issues.append("blurry")

    if brightness < 60:
        issues.append("too dark")

    if brightness > 200:
        issues.append("too bright")

    if contrast < 25:
        issues.append("low contrast")

    if issues:
        quality = "POOR: " + ", ".join(issues)
    else:
        quality = "GOOD"

    return quality, blur, brightness, contrast


def analyze_colors(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    h, s, v = cv2.split(hsv)

    red = (
        ((h < 10) | (h > 170))
        & (s > 140)
        & (v > 70)
    ).astype(np.uint8)

    white = (
        (s < 40)
        & (v > 200)
    ).astype(np.uint8)

    return red, white


def irregularity(mask):
    kernel = np.ones((5, 5), np.uint8)

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_OPEN,
        kernel
    )

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if not contours:
        return 0.0, None

    contour = max(
        contours,
        key=cv2.contourArea
    )

    contour_area = cv2.contourArea(contour)
    hull = cv2.convexHull(contour)
    hull_area = cv2.contourArea(hull)

    if hull_area == 0:
        return 0.0, contour

    score = 1 - contour_area / hull_area

    return score, contour


def screen_image(path):

    print()
    print("=" * 50)
    print("ORAL SCREENING")
    print("=" * 50)

    print("Image:", os.path.basename(path))

    img = cv2.imread(path)

    if img is None:
        print("ERROR: Cannot read image.")
        return

    img = cv2.resize(img, (400, 400))

    # IMAGE QUALITY
    quality, blur, brightness, contrast = check_quality(img)

    # COLOR ANALYSIS
    red, white = analyze_colors(img)

    red_percentage = red.mean() * 100
    white_percentage = white.mean() * 100

    # LESION
    lesion = cv2.bitwise_or(red, white)

    # BORDER
    border_score, contour = irregularity(lesion)

    # RISK SCORE
    score = (
        min(red_percentage * 3, 40)
        + min(white_percentage * 2, 30)
        + min(border_score * 100, 30)
    )

    if score < 25:
        risk = "LOW"
    elif score < 50:
        risk = "MODERATE"
    else:
        risk = "HIGH"

    # FINDINGS
    findings = []

    if red_percentage > 3:
        findings.append("Red region detected")

    if white_percentage > 3:
        findings.append("White region detected")

    if border_score > 0.3:
        findings.append("Irregular region detected")

    if not findings:
        findings.append("No major visual feature detected")

    # PRINT RESULTS
    print()
    print("IMAGE QUALITY")
    print("------------------------------")
    print("Quality    :", quality)
    print("Blur score :", round(blur, 2))
    print("Brightness :", round(brightness, 2))
    print("Contrast   :", round(contrast, 2))

    print()
    print("VISUAL ANALYSIS")
    print("------------------------------")
    print("Red area   :", round(red_percentage, 2), "%")
    print("White area :", round(white_percentage, 2), "%")
    print("Border     :", round(border_score, 2))

    print()
    print("SCREENING RESULT")
    print("------------------------------")
    print("Risk score :", round(score, 2), "/ 100")
    print("Risk level :", risk)

    print()
    print("Findings:")

    for finding in findings:
        print("-", finding)

    print()

    # CREATE RESULT IMAGE
    result = img.copy()

    # Red areas -> red
    result[red > 0] = (0, 0, 255)

    # White areas -> yellow
    result[white > 0] = (255, 255, 0)

    # Draw border
    if contour is not None:
        cv2.drawContours(
            result,
            [contour],
            -1,
            (0, 255, 0),
            2
        )

    # SAVE RESULT
    filename = os.path.splitext(path)[0]
    output_path = filename + "_result.png"

    cv2.imwrite(output_path, result)

    print()
    print("Result saved:")
    print(output_path)

    # SHOW RESULT
    cv2.imshow("Oral Screening Result", result)

    print()
    print("Close the image window to continue.")

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# OPEN FILE SELECTOR

root = tk.Tk()
root.withdraw()

print()
print("=" * 50)
print("ORAL LESION SCREENING")
print("=" * 50)

print()
print("Select one or more oral images.")

file_paths = filedialog.askopenfilenames(
    title="Select Oral Images",
    filetypes=[
        (
            "Image files",
            "*.jpg *.jpeg *.png *.bmp"
        ),
        (
            "All files",
            "*.*"
        )
    ]
)

root.destroy()


# PROCESS IMAGES

if not file_paths:

    print()
    print("No image selected.")

else:

    print()
    print("Selected images:")

    for path in file_paths:
        print("-", os.path.basename(path))

    for path in file_paths:
        screen_image(path)


print()
print("=" * 50)
print("SCREENING COMPLETED")
print("=" * 50)
