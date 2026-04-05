import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import os


class ImageConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Converter")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        self.input_path = None
        self.output_format = tk.StringVar(value="PNG")

        self.create_widgets()

    def create_widgets(self):
        # Title
        title_label = tk.Label(
            self.root,
            text="Image Converter",
            font=("Arial", 20, "bold")
        )
        title_label.pack(pady=20)

        # Select Image Frame
        select_frame = tk.Frame(self.root)
        select_frame.pack(pady=10)

        tk.Label(select_frame, text="Selected Image:", font=("Arial", 10)).pack(side=tk.LEFT, padx=10)
        self.path_label = tk.Label(select_frame, text="No image selected", font=("Arial", 9), fg="gray")
        self.path_label.pack(side=tk.LEFT, padx=5)

        tk.Button(
            self.root,
            text="Browse Image",
            command=self.browse_image,
            bg="#AF4CA8",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15
        ).pack(pady=10)

        # Output Format Frame
        format_frame = tk.Frame(self.root)
        format_frame.pack(pady=15)

        tk.Label(format_frame, text="Convert to:", font=("Arial", 12)).pack(side=tk.LEFT, padx=10)

        formats = ["PNG", "JPEG", "BMP", "GIF", "PDF", "TIFF", "WEBP", "ICO"]
        self.format_menu = tk.OptionMenu(format_frame, self.output_format, *formats)
        self.format_menu.config(font=("Arial", 11), width=10)
        self.format_menu.pack(side=tk.LEFT, padx=10)

        # Preview Frame
        preview_frame = tk.LabelFrame(self.root, text="Preview", font=("Arial", 12))
        preview_frame.pack(pady=15, padx=20, fill=tk.BOTH, expand=True)

        self.preview_label = tk.Label(preview_frame, text="No preview available", font=("Arial", 10), fg="gray")
        self.preview_label.pack(expand=True)

        # Convert Button
        tk.Button(
            self.root,
            text="Convert Image",
            command=self.convert_image,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12, "bold"),
            width=20
        ).pack(pady=10)

        # Status Label
        self.status_label = tk.Label(self.root, text="", font=("Arial", 10), fg="green")
        self.status_label.pack(pady=5)

    def browse_image(self):
        file_path = filedialog.askopenfilename(
            title="Select an Image",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff *.webp *.ico"),
                ("All Files", "*.*")
            ]
        )

        if file_path:
            self.input_path = file_path
            filename = os.path.basename(file_path)
            self.path_label.config(text=filename, fg="black")
            self.show_preview(file_path)

    def show_preview(self, file_path):
        try:
            img = Image.open(file_path)
            img.thumbnail((150, 150))

            from PIL import ImageTk
            self.preview_image = ImageTk.PhotoImage(img)
            self.preview_label.config(image=self.preview_image, text="")
        except Exception as e:
            self.preview_label.config(text=f"Preview error: {str(e)}")

    def convert_image(self):
        if not self.input_path:
            messagebox.showwarning("Warning", "Please select an image first!")
            return

        try:
            img = Image.open(self.input_path)

            # Handle RGBA to RGB conversion for JPEG
            output_format = self.output_format.get().upper()
            if output_format == "JPEG" and img.mode == "RGBA":
                img = img.convert("RGB")
            elif output_format == "ICO" and img.mode != "RGBA":
                img = img.convert("RGBA")

            # Get output path
            base_name = os.path.splitext(self.input_path)[0]
            extensions = {
                "PNG": ".png", "JPEG": ".jpg", "JPG": ".jpg",
                "BMP": ".bmp", "GIF": ".gif", "PDF": ".pdf",
                "TIFF": ".tiff", "WEBP": ".webp", "ICO": ".ico"
            }
            output_path = base_name + "_converted" + extensions.get(output_format, f".{output_format.lower()}")

            # Save the converted image
            save_kwargs = {}
            if output_format == "JPEG":
                save_kwargs["quality"] = 95
            elif output_format == "PNG":
                save_kwargs["optimize"] = True

            img.save(output_path, output_format, **save_kwargs)

            self.status_label.config(text=f"✓ Converted to {output_format} successfully!")
            messagebox.showinfo("Success", f"Image converted to {output_format}!\nSaved to:\n{output_path}")

        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed: {str(e)}")
            self.status_label.config(text="Conversion failed", fg="red")


def main():
    root = tk.Tk()
    app = ImageConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()
