import qrcode
import os

def generate_qr_code(url: str, filename: str) -> None:
    """
    Generates a QR code from the provided URL and saves it as a PNG image file.

    Parameters:
    url (str): The URL to encode into the QR code.
    filename (str): The name of the file to save the QR code image (will append .png if missing).

    Returns:
    None
    """
    try:
        # Create a QRCode object with default parameters for better flexibility
        qr = qrcode.QRCode(
            version=None,  # Auto-detect version based on data size
            error_correction=qrcode.constants.ERROR_CORRECT_L,  # Low error correction for smaller codes
            box_size=10,  # Size of each box in the QR code
            border=4,  # Border around the QR code
        )
        
        # Add the URL data to the QR code
        qr.add_data(url)
        
        # Generate the QR code, fitting the data automatically
        qr.make(fit=True)
        
        # Create an image from the QR code with black foreground and white background
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Ensure the filename ends with .png for consistency
        if not filename.lower().endswith('.png'):
            filename += '.png'
        
        # Check if file already exists and prompt to overwrite (basic improvement)
        if os.path.exists(filename):
            overwrite = input(f"{filename} already exists. Overwrite? (y/n): ").strip().lower()
            if overwrite != 'y':
                print("Operation cancelled.")
                return
        
        # Save the image to the file
        img.save(filename)
        print(f"QR code successfully saved to {filename}")
    except ValueError as ve:
        print(f"Invalid input: {ve}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Get user input for URL and filename
    url = input("Enter your URL: ").strip()
    filename = input("Enter file name: ").strip()
    
    # Basic validation: Ensure inputs are not empty
    if not url or not filename:
        print("Error: URL and filename cannot be empty.")
    else:
        # Call the function to generate the QR code
        generate_qr_code(url, filename)
