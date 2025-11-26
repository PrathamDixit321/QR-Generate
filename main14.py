# qr code generater 

import qrcode

# Function to generate QR code
def generate_qr_code(link, filename='qr_code.png'):
    # Create a QR Code object
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    
    # Add the link to the QR Code
    qr.add_data(link)
    qr.make(fit=True)

    # Create an image from the QR Code instance
    img = qr.make_image(fill_color="black", back_color="white")

    # Save the image to a file
    img.save(filename)
    print(f"QR code generated and saved as {filename}")

# Example usage
if __name__ == "__main__":
    link = input("Enter the link to generate QR code: ")
    generate_qr_code(link)
