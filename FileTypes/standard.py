from PIL import Image
import sys

def image(image_path: str):
	"""Return the RGB values for every pixel in a JPG image."""
	with Image.open(image_path) as image:
		rgb_image = image.convert("RGB")
		return list(rgb_image.getdata())

def text(text_path: str) -> tuple[str, int]:
	"""Return the text content of a TXT file."""
	with open(text_path, 'r', encoding='utf-8') as file:
		content = file.read()
		return content, len(content)
