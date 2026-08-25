# HEIC to JPEG Converter

A simple and lightweight Python command-line tool to convert **HEIC/HEIF** images into standard **JPEG** format, built using `Pillow` and `pillow-heif`.

---

## Installation & Setup

It is recommended to use a virtual environment (`venv`) to manage project dependencies.

### 1. Create and Activate a Virtual Environment

Run the following commands in your terminal:

**On macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate

```

**On Windows:**

```bash
python -m venv venv
venv\Scripts\activate

```

### 2. Install Dependencies

Once your virtual environment is active, install all required dependencies from the `requirements.txt` file:

```bash
pip install -r requirements.txt

```

---

## Usage

Run the script from your terminal by providing the input HEIC file path and the desired output JPEG file path:

```bash
python script.py <path_to_input.heic> <path_to_output.jpg>

```

### Example

```bash
python script.py image.heic image.jpg

```

---

## Features

* **HEIC Support:** Registers HEIF openers automatically to read Apple's HEIC format seamlessly.
* **High Quality:** Converts images to RGB and saves them at **95% quality** to retain clarity.
* **CLI Interface:** Easy to use via command-line arguments using Python's built-in `argparse`.
