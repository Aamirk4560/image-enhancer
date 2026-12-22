# 🖼️ Image Enhancer

A Streamlit app for quick photo edits in the browser.

## Features

- Filters: grayscale, sepia, invert, brightness, contrast, sharpness and blur
- Add text in any size, color and position
- Compare the original and edited image side by side
- Download as PNG or JPEG

## How it works

The filters use Pillow, and sepia is one NumPy matrix multiplication. Transparency is kept for PNG files and replaced with white for JPEG.

## Getting started

You need Python 3.11 or newer.

```bash
git clone https://github.com/Aamirk4560/image-enhancer.git
cd image-enhancer
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `filters.py` | Filters, text and export |
| `test_filters.py` | Tests |

## Tests

```bash
pip install pytest
python -m pytest
```

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))
