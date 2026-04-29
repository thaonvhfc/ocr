import re
import json
import glm_ocr_text
# import cv2
# from paddleocr import PaddleOCR


# ocr = PaddleOCR(use_angle_cls=True, lang="en")


# def extract_text(image_path):
#     result = ocr.ocr(image_path)

#     lines = []
#     for line in result[0]:
#         text = line[1][0]
#         lines.append(text)

#     return lines


def parse_metadata(lines):

    data = {}

    text = " ".join(lines)

    patterns = {
        "order_number": r"Order Number[:\s]+(\d+)",
        "model": r"Model[:\s]+([A-Z0-9\-]+)",
        "serial_number": r"Serial Number[:\s]+([A-Z0-9]+)",
        "bandwidth": r"Bandwidth[:\s]+([\d\s\-\w]+nm)",
        "grating": r"Grating[:\s]+(.+?)Bandwidth",
    }

    for key, pattern in patterns.items():
        m = re.search(pattern, text)
        if m:
            data[key] = m.group(1).strip()

    return data


def parse_coefficients(lines):

    text = " ".join(lines)

    coef = {}

    patterns = {
        "first_coefficient": r"First Coefficient[:\s]+([-\d\.eE]+)",
        "second_coefficient": r"Second Coefficient[:\s]+([-\d\.eE]+)",
        "third_coefficient": r"Third Coefficient[:\s]+([-\d\.eE]+)",
        "intercept": r"Intercept[:\s]+([-\d\.eE]+)",
        "regression_fit": r"Regression Fit[:\s]+([-\d\.eE]+)",
    }

    for key, pattern in patterns.items():
        m = re.search(pattern, text)
        if m:
            coef[key] = float(m.group(1))

    return coef


def parse_table(lines):

    table = []

    pattern = re.compile(
        r"(\d+\.\d+)\s+(\d+)\s+(\d+\.\d+)\s+(-?\d+\.\d+)"
    )

    for line in lines:

        m = pattern.search(line)

        if m:

            table.append({
                "wavelength_nm": float(m.group(1)),
                "pixel": int(m.group(2)),
                "predicted_wavelength_nm": float(m.group(3)),
                "delta_lambda_nm": float(m.group(4))
            })

    return table


def parse_straylight(lines):

    text = " ".join(lines)

    stray = {}

    patterns = {
        "holmium_oxide_444nm": r"Holmium Oxide.*?(\d+\.\d+)",
        "yellow_dye": r"Yellow Dye[:\s]+(\d+\.\d+)",
        "blue_dye": r"Blue Dye[:\s]+(\d+\.\d+)",
        "molybdate": r"Molybdate[:\s]+(\d+\.\d+)",
        "og550_filter": r"OG550 Filter[:\s]+(\d+\.\d+)",
        "rg850_filter": r"RG850 Filter[:\s]+(\d+\.\d+)",
        "fg3_filter": r"FG3 Filter[:\s]+(\d+\.\d+)",
    }

    for key, pattern in patterns.items():
        m = re.search(pattern, text)
        if m:
            stray[key] = float(m.group(1))

    return stray


# def convert_calibration_sheet(image_path):

#     lines = extract_text(image_path)

#     metadata = parse_metadata(lines)
#     coefficients = parse_coefficients(lines)
#     peaks = parse_table(lines)
#     stray = parse_straylight(lines)

#     result = {
#         "spectrometer_calibration": {
#             "metadata": metadata,
#             "calibration_coefficients": coefficients,
#             "calibration_peaks": peaks,
#             "stray_light_measurements": stray
#         }
#     }

#     return result

import glm_ocr_text
def extract_text_from_image(image_url):
    text = glm_ocr_text.extract_text_img(image_url)
    print("Extracted Text:")
    print(text)
    lines = text.splitlines()
    # print(lines)


    metadata = parse_metadata(lines)
    coefficients = parse_coefficients(lines)
    peaks = parse_table(lines)
    stray = parse_straylight(lines)

    result = {
        "spectrometer_calibration": {
            "metadata": metadata,
            "calibration_coefficients": coefficients,
            "calibration_peaks": peaks,
            "stray_light_measurements": stray
        }
    }

    return result


if __name__ == "__main__":

    image_path = r"E:\\apply_team\\OCEAN FX\\OCEAN-FX-XR1-ES\\OFX01405-2-앞장.jpg"

    # data = convert_calibration_sheet(image_path)
    data = extract_text_from_image(image_path)
    
    with open("calibration.json", "w") as f:
        json.dump(data, f, indent=4)


    print("Calibration JSON saved")