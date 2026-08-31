# LSB Steganography Tool

A lightweight Python application for hiding any files inside PNG images using Least Significant Bit (LSB) steganography.
Available as both a modern GUI desktop app and a CLI terminal utility.
![GUI Preview](assets/preview.png)

---

## Features

- Dual Interface: Modern desktop GUI (CustomTkinter) and fast CLI tool.
- Universal Storage: Hide any file type (documents, archives, images, text) inside PNG carriers.
- Payload Metadata: Preserves payload length with a binary header for accurate extraction.
- Safety Checks: Capacity validation prevents payload overflow and image corruption.

---

## 🚀 Installation

Install the required dependencies:
pip install -r requirements.txt

---

## 🖥️ Usage

### Graphical User Interface (GUI)

Run the application with the desktop UI:
python gui.py

### Command Line Interface (CLI)

- Hide a file inside an image:
  python cli.py encode <image_path> <secret_path> <output_path>

Example:
python cli.py encode cover.png secret.txt output.png

- Extract a hidden file from an image:
  python cli.py decode <image_path> <output_path>

Example:
python cli.py decode output.png extracted_secret.txt

---

## 📄 License

This project is open-source and available under the MIT License.
