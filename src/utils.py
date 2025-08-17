import base64

def process_image_file(image_path):
    try:
        with open(image_path, "rb") as image_file:
            image_content = image_file.read()
            base64_image = base64.b64encode(image_content).decode('utf-8')

            return base64_image
    except Exception as e:
        print(f"Error processing image: {e}")
        return None