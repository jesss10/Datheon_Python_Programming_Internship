# Automated File Organizer

This project is a small Python command-line utility that sorts the files directly inside a chosen folder into subfolders such as `Documents`, `Images`, `Videos`, `Archives`, `Code`, and `Others`. It uses each file's extension to choose a category.

## How to use it

You need Python 3. Run these commands in PowerShell from the folder containing `organizer.py`:

```powershell
python .\organizer.py "$HOME\Downloads"
```

That first command is a **dry run**: it prints the planned moves and a summary without changing files. Review the list, then run with `--apply` to move them:

```powershell
python .\organizer.py "$HOME\Downloads" --apply
```

You can point it at any directory you have permission to modify. Try it on a temporary test folder first if you want to see the result safely.

## What the code does

1. `argparse` reads the target folder and optional `--apply` flag.
2. `os.scandir()` lists the folder. The utility handles files in that folder only; it skips subfolders and symbolic links.
3. `EXTENSION_CATEGORIES` maps lowercase file extensions to category names. Unknown extensions go to `Others`.
4. In dry-run mode, it prints the intended destination. In apply mode, it creates a category folder only when needed and moves the file with `shutil.move()`.
5. If the destination filename already exists, the utility uses a numbered name such as `report (1).pdf` rather than overwriting it. Permission and filesystem errors are reported, and processing continues.
6. The final summary reports the planned or completed move count, errors, and category totals.

## Customizing categories

Open `organizer.py` and add or change entries in `EXTENSION_CATEGORIES`. Use lowercase extensions including the dot, for example:

```python
".psd": "Images",
".ipynb": "Code",
```

The category value becomes the subfolder name.
