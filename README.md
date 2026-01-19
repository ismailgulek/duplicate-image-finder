# Duplicate Image Finder

## Introduction

Duplicate Image Finder is a Python script that helps you identify and manage duplicate image files in your projects. With the ever-growing number of images we deal with, it's easy for duplicates to pile up, consuming valuable storage space. This script simplifies the process of finding and managing these duplicates.

Key features:

- Finds duplicate images by content and size.
- Generates an HTML report for easy comparison.
- Provides file locations to help you decide which duplicates to keep or delete.

Inspired from https://github.com/msyshani/Find_duplicate_images

## Getting Started

### Prerequisites

To run the Duplicate Image Finder, you need:

- Python installed on your system.
- The Pillow library. Install it using `pip3 install -r requirements.txt`.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/ismailgulek/duplicate-image-finder.git
   cd duplicate-image-finder
2. How to Use
   ```bash
   python3 find_duplicate_images.py --path "/Path/To/Directory"
